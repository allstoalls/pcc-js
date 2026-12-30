# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_core_ts_propertyHash_25038____ebe85aadea(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_propertyHash_25038____ebe85aadea"
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 6
                if value_5:
                    try:
                        value_6 = local_t2p_l149_a3697c3e83_0.get()
                        if value_6.tag != 6:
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
                value_10 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 != 4
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l149_a3697c3e83_0.get()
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
                value_17 = local_t2p_l150_e87f8ce08f_1.get()
                value_18 = value_17 <= 64.0
                if value_18:
                    try:
                        value_19 = local_t2p_l149_a3697c3e83_0.get()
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
                        value_24 = local_t2p_l149_a3697c3e83_0.get()
                        if value_24.tag != 4:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        value_26 = value_25.encode('utf-16-le')
                        def value_27(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_28 = value_27(value_26)
                        local_t2p_l151_9fc4f6207a_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l151_9fc4f6207a_28)
                    value_31 = value_30
                local_t2p_l152_3241db987f_31 = value_31
                _roots.scopes[-1].append(local_t2p_l152_3241db987f_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l152_3241db987f_31
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                local_t2p_l153_32630c5be0_37 = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_39 = local_t2p_l153_32630c5be0_37
                value_40 = value_39 * 31.0
                value_41 = local_t2p_l152_3241db987f_31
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
                value_48 = local_t2p_l152_3241db987f_31
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = local_t2p_l153_32630c5be0_37
                value_51 = local_t2p_l153_32630c5be0_37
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
                value_60 = local_t2p_l152_3241db987f_31
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                value_62 = local_t2p_l153_32630c5be0_37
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

_linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0 = False
def fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0"
    global _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0 = True
    with state._heap.frame(state, (local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l215_d22d0faa12_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l216_8c17a7d239_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_argumentAlias_30280____2c267c29cc(state, value_4, value_6)
                local_t2p_l217_b4ca42f6f8_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l215_d22d0faa12_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_1ace6f09ebc9cd(value_11, False)
                local_t2p_l218_d0778f7314_12 = value_12
                _roots.scopes[-1].append(local_t2p_l218_d0778f7314_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l217_b4ca42f6f8_7
                value_15 = value_14 >= 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l218_d0778f7314_12
                    value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                    value_19 = value_18 == 31
                    value_16 = value_19
                if value_16:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l218_d0778f7314_12
                            if value_22.tag != 31:
                                raise PortableFault(1, None)
                            value_23 = value_22.cells[0].get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = local_t2p_l217_b4ca42f6f8_7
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
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_21 = value_29
                        except PortableFault as value_30:
                            value_20 = value_30
                            value_21 = None
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(3).value = False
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7 = False
def fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4, local_t2p_l235_26c22d455c_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7"
    global _linked_fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7 = True
    with state._heap.frame(state, (local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4, local_t2p_l235_26c22d455c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l230_8e22a7c75d_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                value_11 = value_10 == 36
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l231_a364d5672e_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13.tag
                    value_15 = value_14 == 4
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l231_a364d5672e_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 4:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = "Failed to set a named property '" + value_17
                        value_19 = value_18 + "' on 'WindowProperties': Named property setter is not supported."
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
                value_22 = local_t2p_l230_8e22a7c75d_0.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                value_25 = _storage._copy_1ace6f09ebc9cd(value_24, False)
                local_t2p_l236_fe30b3e5b5_25 = value_25
                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l236_fe30b3e5b5_25
                value_28 = _storage._read_tag_1ace6f09ebc9cd(value_27, _roots.operands[-1])
                value_29 = value_28 == 16
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l236_fe30b3e5b5_25
                        if value_30.tag != 16:
                            raise PortableFault(1, None)
                        value_31 = value_30.cells[4].get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l231_a364d5672e_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l232_30d45adcf1_2.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l233_e0ea624ee3_3.get()
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l234_99f8724dff_4.get()
                            value_35 = value_36
                        value_37 = value_35
                        if value_35:
                            value_38 = local_t2p_l235_26c22d455c_5.get()
                            value_37 = value_38
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_39 = value_31.invoke(value_32, value_33, value_37, False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l236_fe30b3e5b5_25
                value_41 = _storage._read_tag_1ace6f09ebc9cd(value_40, _roots.operands[-1])
                value_42 = value_41 == 3
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l231_a364d5672e_1.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44.tag
                    value_46 = value_45 == 4
                    value_43 = value_46
                value_47 = value_43
                if value_43:
                    value_48 = local_t2p_l231_a364d5672e_1.get()
                    _stmt_stack[-1].append(value_48)
                    if value_48.tag != 4:
                        raise PortableFault(1, None)
                    value_49 = value_48._read(0)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_50)
                    value_52 = value_51 >= 0.0
                    value_47 = value_52
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l233_e0ea624ee3_3.get()
                        value_54 = not (value_53)
                        value_55 = value_54
                        if not value_54:
                            value_56 = local_t2p_l234_99f8724dff_4.get()
                            value_57 = not (value_56)
                            value_55 = value_57
                        value_58 = value_55
                        if not value_55:
                            value_59 = local_t2p_l235_26c22d455c_5.get()
                            value_60 = not (value_59)
                            value_58 = value_60
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_61 = _Cell("t2p: defining array exotic descriptors is not translated yet")
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_61)
                                _stmt_stack[-1].append(value_62)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_63 = local_t2p_l230_8e22a7c75d_0.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l231_a364d5672e_1.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65.tag != 4:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(0)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_67)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l232_30d45adcf1_2.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6(state, value_64, value_69, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l236_fe30b3e5b5_25
                value_74 = _storage._read_tag_1ace6f09ebc9cd(value_73, _roots.operands[-1])
                value_75 = value_74 == 30
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l231_a364d5672e_1.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77.tag
                    value_79 = value_78 == 4
                    value_76 = value_79
                if value_76:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l236_fe30b3e5b5_25
                            if value_80.tag != 30:
                                raise PortableFault(1, None)
                            value_81 = value_80.cells[1].get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l231_a364d5672e_1.get()
                            _stmt_stack[-1].append(value_83)
                            if value_83.tag != 4:
                                raise PortableFault(1, None)
                            value_84 = value_83._read(0)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_82, value_85)
                            local_t2p_l237_c486ecb3d7_86 = value_86
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l237_c486ecb3d7_86
                            value_89 = value_88 < 0.0
                            if value_89:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l231_a364d5672e_1.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_91)
                                    value_93 = value_92 + ""
                                    value_94 = "Cannot redefine property: " + value_93
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_95)
                                    _stmt_stack[-1].append(value_96)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_97 = local_t2p_l236_fe30b3e5b5_25
                            if value_97.tag != 30:
                                raise PortableFault(1, None)
                            value_98 = value_97.cells[0].get()
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l237_c486ecb3d7_86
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
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(True)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            local_t2p_l238_82cc8a8f4f_106 = value_106
                            _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_106)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_108 = local_t2p_l233_e0ea624ee3_3.get()
                            value_109 = not (value_108)
                            value_110 = value_109
                            if not value_109:
                                value_111 = local_t2p_l234_99f8724dff_4.get()
                                value_112 = not (value_111)
                                value_110 = value_112
                            value_113 = value_110
                            if not value_110:
                                value_114 = local_t2p_l235_26c22d455c_5.get()
                                value_113 = value_114
                            value_115 = value_113
                            if not value_113:
                                value_116 = local_t2p_l232_30d45adcf1_2.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l238_82cc8a8f4f_106
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_117, value_119)
                                value_121 = not (value_120)
                                value_115 = value_121
                            if value_115:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l231_a364d5672e_1.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_123)
                                    value_125 = value_124 + ""
                                    value_126 = "Cannot redefine property: " + value_125
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l230_8e22a7c75d_0.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l231_a364d5672e_1.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_130, value_132)
                local_t2p_l239_4a1fc9c484_133 = value_133
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l239_4a1fc9c484_133
                value_136 = value_135 < 0.0
                value_137 = value_136
                if value_136:
                    value_138 = local_t2p_l230_8e22a7c75d_0.get()
                    _stmt_stack[-1].append(value_138)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    _stmt_stack[-1].append(value_139)
                    value_140 = (value_139._fields[8].get() if value_139._addressed & (1 << 8) else value_139._fields[8])
                    value_141 = not (value_140)
                    value_137 = value_141
                if value_137:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l231_a364d5672e_1.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_143)
                        value_145 = value_144 + ", object is not extensible"
                        value_146 = "Cannot add property " + value_145
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_147)
                        _stmt_stack[-1].append(value_148)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_149 = local_t2p_l231_a364d5672e_1.get()
                        value_150 = local_t2p_l232_30d45adcf1_2.get()
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_153 = local_t2p_l233_e0ea624ee3_3.get()
                        value_154 = local_t2p_l234_99f8724dff_4.get()
                        value_155 = local_t2p_l235_26c22d455c_5.get()
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_149, value_150, value_151, value_152, False, value_153, value_154, value_155, "")
                        local_t2p_l240_b2de68daa3_156 = _roots.bind(_Cell(value_156))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_158 = _roots.keep(local_t2p_l240_b2de68daa3_156)
                    value_159 = value_158
                local_t2p_l241_ea025e53d8_159 = value_159
                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_161 = local_t2p_l239_4a1fc9c484_133
                value_162 = value_161 >= 0.0
                if value_162:
                    try:
                        value_163 = None
                        try:
                            value_165 = local_t2p_l230_8e22a7c75d_0.get()
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = (value_166._fields[3].get() if value_166._addressed & (1 << 3) else value_166._fields[3])
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            value_164 = value_168
                        except PortableFault as value_169:
                            value_163 = value_169
                            value_164 = None
                        value_170 = local_t2p_l239_4a1fc9c484_133
                        value_171 = value_170
                        if math.isnan(value_171):
                            value_171 = 0
                        elif math.isinf(value_171):
                            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                        else:
                            value_171 = int(value_171)
                        value_172 = int(value_171) & ((1 << 64) - 1)
                        value_173 = local_t2p_l241_ea025e53d8_159
                        if value_163 is not None:
                            raise value_163
                        if value_172 < 0 or value_172 >= len(value_164.cells):
                            raise PortableFault(1, None)
                        value_164.cells[value_172].value = value_173
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l230_8e22a7c75d_0.get()
                        _stmt_stack[-1].append(value_174)
                        if value_174 is None:
                            raise PortableFault(1, None)
                        value_175 = value_174.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = (value_175._fields[3].get() if value_175._addressed & (1 << 3) else value_175._fields[3])
                        _stmt_stack[-1].append(value_176)
                        if value_176 is None:
                            raise PortableFault(1, None)
                        value_177 = value_176.get()
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l241_ea025e53d8_159
                        value_179 = value_177.capacity
                        try:
                            value_177.cells.append(_Cell(value_178))
                            value_180 = len(value_177.cells)
                            value_177.capacity = value_179 if value_180 <= value_179 else max(value_180, max(1, value_179 * 2))
                            if value_177.capacity != value_179:
                                value_177.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff = False
def fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff"
    global _linked_fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff = True
    with state._heap.frame(state, (local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l348_5ae7dcd2e8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 4
                if value_5:
                    try:
                        value_6 = -(2.0)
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
                value_7 = local_t2p_l348_5ae7dcd2e8_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_9)
                local_t2p_l349_5e2d6d5316_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l349_5e2d6d5316_10
                value_13 = value_12 >= 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l349_5e2d6d5316_10
                        value_15 = local_t2p_l347_8684e3be51_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                        value_18 = value_14 < value_17
                        if value_18:
                            value_20 = local_t2p_l349_5e2d6d5316_10
                            value_19 = value_20
                        else:
                            value_21 = -(1.0)
                            value_19 = value_21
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
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l348_5ae7dcd2e8_1.get()
                        if value_22.tag != 4:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        value_24 = value_23.encode('utf-16-le')
                        def value_25(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_26 = value_25(value_24)
                        local_t2p_l350_8dda48208b_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l350_8dda48208b_26)
                    value_29 = value_28
                local_t2p_l351_b2d5fd1391_29 = value_29
                _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l351_b2d5fd1391_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = 0.0
                else:
                    value_38 = local_t2p_l351_b2d5fd1391_29
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = 0.0
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_42 = value_39.cells[value_41].get()
                    value_37 = value_42
                local_t2p_l352_a99d0414e6_42 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l352_a99d0414e6_42
                value_45 = value_44 < 48.0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l352_a99d0414e6_42
                    value_48 = value_47 > 57.0
                    value_46 = value_48
                value_49 = value_46
                if value_46:
                    value_50 = local_t2p_l352_a99d0414e6_42
                    value_51 = value_50 != 45.0
                    value_49 = value_51
                value_52 = value_49
                if value_49:
                    value_53 = local_t2p_l352_a99d0414e6_42
                    value_54 = value_53 != 73.0
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l352_a99d0414e6_42
                    value_57 = value_56 != 78.0
                    value_55 = value_57
                if value_55:
                    try:
                        value_58 = -(2.0)
                        return value_58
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
                value_59 = local_t2p_l348_5ae7dcd2e8_1.get()
                _stmt_stack[-1].append(value_59)
                if value_59.tag != 4:
                    raise PortableFault(1, None)
                value_60 = value_59._read(0)
                value_61 = value_60 == "-0"
                value_62 = value_61
                if not value_61:
                    value_63 = local_t2p_l348_5ae7dcd2e8_1.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_64)
                    value_66 = value_65
                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_66,))
                    _stmt_stack[-1].append(value_67)
                    state._heap.poll()
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_68)
                    value_70 = local_t2p_l348_5ae7dcd2e8_1.get()
                    _stmt_stack[-1].append(value_70)
                    if value_70.tag != 4:
                        raise PortableFault(1, None)
                    value_71 = value_70._read(0)
                    value_72 = value_69 == value_71
                    value_62 = value_72
                if value_62:
                    value_74 = -(1.0)
                    value_73 = value_74
                else:
                    value_75 = -(2.0)
                    value_73 = value_75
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

_linked_fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b = False
def fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, local_t2p_l404_5f22ac6c13_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b"
    global _linked_fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b = True
    with state._heap.frame(state, (local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, local_t2p_l404_5f22ac6c13_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l402_f15f260e94_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l402_f15f260e94_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                    value_13 = value_12 == 33
                    value_7 = value_13
                if value_7:
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l402_f15f260e94_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                            if value_17.tag != 33:
                                raise PortableFault(1, None)
                            value_18 = value_17.cells[0].get()
                            local_t2p_l405_1e5446f27f_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l405_1e5446f27f_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l405_1e5446f27f_18
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l403_6b35d8057f_1.get()
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_viewNumber_52227____5f5a6bea8f(state, value_23, value_25)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l404_5f22ac6c13_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f(state, value_21, value_27, value_29)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l402_f15f260e94_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l403_6b35d8057f_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_numberKey_64073____6b5fbe2866(state, value_34)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l404_5f22ac6c13_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_32, value_36, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6 = False
def fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6"
    global _linked_fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6 = True
    with state._heap.frame(state, (local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l406_d8306e591d_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_1ace6f09ebc9cd(value_6, False)
                local_t2p_l409_9f61996219_7 = value_7
                _roots.scopes[-1].append(local_t2p_l409_9f61996219_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l409_9f61996219_7
                value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                value_11 = value_10 != 3
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: missing array storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_14 = local_t2p_l407_abe4c55afc_1.get()
                value_15 = local_t2p_l409_9f61996219_7
                if value_15.tag != 3:
                    raise PortableFault(1, None)
                value_16 = value_15.cells[0].get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_14 < value_20
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l409_9f61996219_7
                    if value_23.tag != 3:
                        raise PortableFault(1, None)
                    value_24 = value_23.cells[1].get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = local_t2p_l407_abe4c55afc_1.get()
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
                    value_22 = value_29
                local_t2p_l410_988862de5b_29 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l406_d8306e591d_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l407_abe4c55afc_1.get()
                        local_t2p_l411_d1da75cbbd_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l411_d1da75cbbd_33
                    value_36 = value_35 == 0.0
                    if value_36:
                        value_37 = "0"
                    else:
                        value_38 = local_t2p_l411_d1da75cbbd_33
                        value_39 = _roots.keep(_t2p_float_text(value_38, 64, "Decimal"))
                        value_37 = value_39
                    value_40 = _roots.keep(value_37)
                value_41 = "" + value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_32, value_42)
                local_t2p_l412_d6f2a82f83_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l410_988862de5b_29
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l409_9f61996219_7
                    if value_47.tag != 3:
                        raise PortableFault(1, None)
                    value_48 = value_47.cells[2].get()
                    _stmt_stack[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                    value_46 = value_50
                value_51 = value_46
                if not value_46:
                    value_52 = local_t2p_l412_d6f2a82f83_43
                    value_53 = value_52 >= 0.0
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l406_d8306e591d_0.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l412_d6f2a82f83_43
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
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[7].get() if value_63._addressed & (1 << 7) else value_63._fields[7])
                        value_65 = not (value_64)
                        value_54 = value_65
                    value_51 = value_54
                if value_51:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_66 = local_t2p_l407_abe4c55afc_1.get()
                                local_t2p_l413_db0194291d_66 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l413_db0194291d_66
                            value_69 = value_68 == 0.0
                            if value_69:
                                value_70 = "0"
                            else:
                                value_71 = local_t2p_l413_db0194291d_66
                                value_72 = _roots.keep(_t2p_float_text(value_71, 64, "Decimal"))
                                value_70 = value_72
                            value_73 = _roots.keep(value_70)
                        value_74 = value_73 + ""
                        value_75 = "Cannot redefine property: " + value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_76)
                        _stmt_stack[-1].append(value_77)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l407_abe4c55afc_1.get()
                value_79 = local_t2p_l409_9f61996219_7
                if value_79.tag != 3:
                    raise PortableFault(1, None)
                value_80 = value_79.cells[2].get()
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                value_83 = value_78 >= value_82
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l409_9f61996219_7
                    if value_85.tag != 3:
                        raise PortableFault(1, None)
                    value_86 = value_85.cells[2].get()
                    _stmt_stack[-1].append(value_86)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                    value_89 = not (value_88)
                    value_84 = value_89
                if value_84:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_90 = local_t2p_l407_abe4c55afc_1.get()
                                local_t2p_l414_2e85eb511f_90 = value_90
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = local_t2p_l414_2e85eb511f_90
                            value_93 = value_92 == 0.0
                            if value_93:
                                value_94 = "0"
                            else:
                                value_95 = local_t2p_l414_2e85eb511f_90
                                value_96 = _roots.keep(_t2p_float_text(value_95, 64, "Decimal"))
                                value_94 = value_96
                            value_97 = _roots.keep(value_94)
                        value_98 = value_97 + ", object is not extensible"
                        value_99 = "Cannot define property " + value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_100)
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
                value_102 = local_t2p_l410_988862de5b_29
                value_103 = not (value_102)
                value_104 = value_103
                if value_103:
                    value_105 = local_t2p_l412_d6f2a82f83_43
                    value_106 = value_105 < 0.0
                    value_104 = value_106
                value_107 = value_104
                if value_104:
                    value_108 = local_t2p_l406_d8306e591d_0.get()
                    _stmt_stack[-1].append(value_108)
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    _stmt_stack[-1].append(value_109)
                    value_110 = (value_109._fields[8].get() if value_109._addressed & (1 << 8) else value_109._fields[8])
                    value_111 = not (value_110)
                    value_107 = value_111
                if value_107:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_112 = local_t2p_l407_abe4c55afc_1.get()
                                local_t2p_l415_301f0c8f2d_112 = value_112
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_114 = local_t2p_l415_301f0c8f2d_112
                            value_115 = value_114 == 0.0
                            if value_115:
                                value_116 = "0"
                            else:
                                value_117 = local_t2p_l415_301f0c8f2d_112
                                value_118 = _roots.keep(_t2p_float_text(value_117, 64, "Decimal"))
                                value_116 = value_118
                            value_119 = _roots.keep(value_116)
                        value_120 = value_119 + ", object is not extensible"
                        value_121 = "Cannot define property " + value_120
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_122)
                        _stmt_stack[-1].append(value_123)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_124 = local_t2p_l412_d6f2a82f83_43
                value_125 = value_124 >= 0.0
                if value_125:
                    _stmt_stack.append([])
                    try:
                        value_126 = None
                        try:
                            value_128 = local_t2p_l406_d8306e591d_0.get()
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = (value_129._fields[3].get() if value_129._addressed & (1 << 3) else value_129._fields[3])
                            _stmt_stack[-1].append(value_130)
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130.get()
                            _stmt_stack[-1].append(value_131)
                            value_127 = value_131
                        except PortableFault as value_132:
                            value_126 = value_132
                            value_127 = None
                        value_133 = local_t2p_l412_d6f2a82f83_43
                        value_134 = value_133
                        if math.isnan(value_134):
                            value_134 = 0
                        elif math.isinf(value_134):
                            value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                        else:
                            value_134 = int(value_134)
                        value_135 = int(value_134) & ((1 << 64) - 1)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_136 = local_t2p_l407_abe4c55afc_1.get()
                                        local_t2p_l416_80449e707c_136 = value_136
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_138 = local_t2p_l416_80449e707c_136
                                    value_139 = value_138 == 0.0
                                    if value_139:
                                        value_140 = "0"
                                    else:
                                        value_141 = local_t2p_l416_80449e707c_136
                                        value_142 = _roots.keep(_t2p_float_text(value_141, 64, "Decimal"))
                                        value_140 = value_142
                                    value_143 = _roots.keep(value_140)
                                value_144 = "" + value_143
                                value_145 = value_144
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                _stmt_stack[-1].append(value_146)
                                state._heap.poll()
                                value_147 = local_t2p_l408_0278637f05_2.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_148)
                                state._heap.poll()
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_149)
                                state._heap.poll()
                                value_150 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_146, value_147, value_148, value_149, False, True, True, True, ""))
                                local_t2p_l417_d86c330bbb_150 = _roots.bind(_Cell(value_150))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_152 = _roots.keep(local_t2p_l417_d86c330bbb_150)
                            value_153 = value_152
                        if value_126 is not None:
                            raise value_126
                        if value_135 < 0 or value_135 >= len(value_127.cells):
                            raise PortableFault(1, None)
                        value_127.cells[value_135].value = value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_154 = local_t2p_l407_abe4c55afc_1.get()
                        value_155 = local_t2p_l409_9f61996219_7
                        if value_155.tag != 3:
                            raise PortableFault(1, None)
                        value_156 = value_155.cells[0].get()
                        _stmt_stack[-1].append(value_156)
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = len(value_157.cells)
                        value_159 = int(value_158) & ((1 << 64) - 1)
                        value_160 = float(value_159)
                        value_161 = value_154 < value_160
                        if value_161:
                            try:
                                value_162 = None
                                try:
                                    value_164 = local_t2p_l409_9f61996219_7
                                    if value_164.tag != 3:
                                        raise PortableFault(1, None)
                                    value_165 = value_164.cells[0].get()
                                    if value_165 is None:
                                        raise PortableFault(1, None)
                                    value_166 = value_165.get()
                                    value_163 = value_166
                                except PortableFault as value_167:
                                    value_162 = value_167
                                    value_163 = None
                                value_168 = local_t2p_l407_abe4c55afc_1.get()
                                value_169 = value_168
                                if math.isnan(value_169):
                                    value_169 = 0
                                elif math.isinf(value_169):
                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                else:
                                    value_169 = int(value_169)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                value_171 = local_t2p_l408_0278637f05_2.get()
                                if value_162 is not None:
                                    raise value_162
                                if value_170 < 0 or value_170 >= len(value_163.cells):
                                    raise PortableFault(1, None)
                                value_163.cells[value_170].value = value_171
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_172 = None
                                try:
                                    value_174 = local_t2p_l409_9f61996219_7
                                    if value_174.tag != 3:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.cells[1].get()
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    value_173 = value_176
                                except PortableFault as value_177:
                                    value_172 = value_177
                                    value_173 = None
                                value_178 = local_t2p_l407_abe4c55afc_1.get()
                                value_179 = value_178
                                if math.isnan(value_179):
                                    value_179 = 0
                                elif math.isinf(value_179):
                                    value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                else:
                                    value_179 = int(value_179)
                                value_180 = int(value_179) & ((1 << 64) - 1)
                                if value_172 is not None:
                                    raise value_172
                                if value_180 < 0 or value_180 >= len(value_173.cells):
                                    raise PortableFault(1, None)
                                value_173.cells[value_180].value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_181 = local_t2p_l407_abe4c55afc_1.get()
                                value_182 = local_t2p_l409_9f61996219_7
                                if value_182.tag != 3:
                                    raise PortableFault(1, None)
                                value_183 = value_182.cells[0].get()
                                _stmt_stack[-1].append(value_183)
                                if value_183 is None:
                                    raise PortableFault(1, None)
                                value_184 = value_183.get()
                                _stmt_stack[-1].append(value_184)
                                value_185 = len(value_184.cells)
                                value_186 = int(value_185) & ((1 << 64) - 1)
                                value_187 = float(value_186)
                                value_188 = value_181 == value_187
                                if value_188:
                                    _stmt_stack.append([])
                                    try:
                                        value_189 = local_t2p_l409_9f61996219_7
                                        if value_189.tag != 3:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.cells[0].get()
                                        _stmt_stack[-1].append(value_190)
                                        if value_190 is None:
                                            raise PortableFault(1, None)
                                        value_191 = value_190.get()
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = local_t2p_l408_0278637f05_2.get()
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = value_191.capacity
                                        try:
                                            value_191.cells.append(_Cell(value_192))
                                            value_194 = len(value_191.cells)
                                            value_191.capacity = value_193 if value_194 <= value_193 else max(value_194, max(1, value_193 * 2))
                                            if value_191.capacity != value_193:
                                                value_191.owner = object()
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
                                        value_195 = local_t2p_l409_9f61996219_7
                                        if value_195.tag != 3:
                                            raise PortableFault(1, None)
                                        value_196 = value_195.cells[1].get()
                                        _stmt_stack[-1].append(value_196)
                                        if value_196 is None:
                                            raise PortableFault(1, None)
                                        value_197 = value_196.get()
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = value_197.capacity
                                        try:
                                            value_197.cells.append(_Cell(True))
                                            value_199 = len(value_197.cells)
                                            value_197.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
                                            if value_197.capacity != value_198:
                                                value_197.owner = object()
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
                                        value_200 = local_t2p_l406_d8306e591d_0.get()
                                        _stmt_stack[-1].append(value_200)
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = (value_201._fields[3].get() if value_201._addressed & (1 << 3) else value_201._fields[3])
                                        _stmt_stack[-1].append(value_202)
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202.get()
                                        _stmt_stack[-1].append(value_203)
                                        def value_204():
                                            nonlocal local_t2p_l410_988862de5b_29, local_t2p_l412_d6f2a82f83_43
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_205 = local_t2p_l407_abe4c55afc_1.get()
                                                            local_t2p_l418_86f5d81ddc_205 = value_205
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_207 = local_t2p_l418_86f5d81ddc_205
                                                        value_208 = value_207 == 0.0
                                                        if value_208:
                                                            value_209 = "0"
                                                        else:
                                                            value_210 = local_t2p_l418_86f5d81ddc_205
                                                            value_211 = _roots.keep(_t2p_float_text(value_210, 64, "Decimal"))
                                                            value_209 = value_211
                                                        value_212 = _roots.keep(value_209)
                                                    value_213 = "" + value_212
                                                    value_214 = value_213
                                                    value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                    _stmt_stack[-1].append(value_215)
                                                    state._heap.poll()
                                                    value_216 = local_t2p_l408_0278637f05_2.get()
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_217)
                                                    state._heap.poll()
                                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_218)
                                                    state._heap.poll()
                                                    value_219 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_215, value_216, value_217, value_218, False, True, True, True, ""))
                                                    local_t2p_l419_2e543eb58d_219 = _roots.bind(_Cell(value_219))
                                                value_221 = _roots.keep(local_t2p_l419_2e543eb58d_219)
                                                value_222 = value_221
                                            return value_222
                                        value_223 = _roots.keep(value_204())
                                        value_224 = value_203.capacity
                                        try:
                                            value_203.cells.append(_Cell(value_223))
                                            value_225 = len(value_203.cells)
                                            value_203.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                                            if value_203.capacity != value_224:
                                                value_203.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
            _stmt_stack.append([])
            try:
                value_226 = local_t2p_l407_abe4c55afc_1.get()
                value_227 = local_t2p_l409_9f61996219_7
                if value_227.tag != 3:
                    raise PortableFault(1, None)
                value_228 = value_227.cells[2].get()
                _stmt_stack[-1].append(value_228)
                if value_228 is None:
                    raise PortableFault(1, None)
                value_229 = value_228.get()
                _stmt_stack[-1].append(value_229)
                value_230 = (value_229._fields[0].get() if value_229._addressed & (1 << 0) else value_229._fields[0])
                value_231 = value_226 > value_230
                if value_231:
                    try:
                        value_232 = None
                        try:
                            value_234 = local_t2p_l409_9f61996219_7
                            if value_234.tag != 3:
                                raise PortableFault(1, None)
                            value_235 = value_234.cells[2].get()
                            if value_235 is None:
                                raise PortableFault(1, None)
                            value_236 = value_235.get()
                            value_233 = value_236
                        except PortableFault as value_237:
                            value_232 = value_237
                            value_233 = None
                        if value_232 is not None:
                            raise value_232
                        value_233._cell(1).value = False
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
                value_238 = local_t2p_l407_abe4c55afc_1.get()
                value_239 = local_t2p_l409_9f61996219_7
                if value_239.tag != 3:
                    raise PortableFault(1, None)
                value_240 = value_239.cells[2].get()
                _stmt_stack[-1].append(value_240)
                if value_240 is None:
                    raise PortableFault(1, None)
                value_241 = value_240.get()
                _stmt_stack[-1].append(value_241)
                value_242 = (value_241._fields[0].get() if value_241._addressed & (1 << 0) else value_241._fields[0])
                value_243 = value_238 >= value_242
                if value_243:
                    try:
                        value_244 = None
                        try:
                            value_246 = local_t2p_l409_9f61996219_7
                            if value_246.tag != 3:
                                raise PortableFault(1, None)
                            value_247 = value_246.cells[2].get()
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247.get()
                            value_245 = value_248
                        except PortableFault as value_249:
                            value_244 = value_249
                            value_245 = None
                        value_250 = local_t2p_l407_abe4c55afc_1.get()
                        value_251 = value_250 + 1.0
                        if value_244 is not None:
                            raise value_244
                        value_245._cell(0).value = value_251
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811 = False
def fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811"
    global _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811, unit_232313f05355, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811 = True
    with state._heap.frame(state, (local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                value_5 = value_4
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                local_t2p_l661_e945fede9b_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l660_4f8a1c8e3f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l660_4f8a1c8e3f_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("prototype")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l661_e945fede9b_6.value = value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l660_4f8a1c8e3f_2.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        if value_17:
                            try:
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                local_t2p_l661_e945fede9b_6.value = value_18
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
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l658_63d3135f75_0.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l659_baca5b472a_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l660_4f8a1c8e3f_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l661_e945fede9b_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23(state, value_20, value_22, value_24, value_30)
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

_linked_fn_t2p_rt_core_ts_constructWith_96497____76d4c534de = False
def fn_t2p_rt_core_ts_constructWith_96497____76d4c534de(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3):
    "Generated function: fn_t2p_rt_core_ts_constructWith_96497____76d4c534de"
    global _linked_fn_t2p_rt_core_ts_constructWith_96497____76d4c534de, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_constructWith_96497____76d4c534de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_constructWith_96497____76d4c534de = True
    with state._heap.frame(state, (local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l737_ae3796d40f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l740_230f100a43_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l741_e8080ec6eb_9 = value_9
                _roots.scopes[-1].append(local_t2p_l741_e8080ec6eb_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l739_4aee615c49_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l741_e8080ec6eb_9
                value_13 = local_t2p_l738_fd51c84d26_1.get()
                _stmt_stack[-1].append(value_13)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_14 = value_11.invoke(value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l742_10aee942ea_14 = value_14
                _roots.scopes[-1].append(local_t2p_l742_10aee942ea_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l742_10aee942ea_14
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    value_20 = local_t2p_l742_10aee942ea_14
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l741_e8080ec6eb_9
                    value_19 = value_21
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

_linked_fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c = False
def fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1):
    "Generated function: fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c"
    global _linked_fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c = True
    with state._heap.frame(state, (local_t2p_l788_cc7389185a_0, local_t2p_l789_b9b5eeef75_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l789_b9b5eeef75_1.get()
                value_4 = local_t2p_l788_cc7389185a_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_3 < value_8
                if value_9:
                    try:
                        value_10 = local_t2p_l788_cc7389185a_0.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = local_t2p_l789_b9b5eeef75_1.get()
                        value_13 = value_12
                        if math.isnan(value_13):
                            value_13 = 0
                        elif math.isinf(value_13):
                            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                        else:
                            value_13 = int(value_13)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        if value_14 < 0 or value_14 >= len(value_11.cells):
                            raise PortableFault(1, None)
                        value_15 = value_11.cells[value_14].get()
                        _roots.operands[0].append(value_15)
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
            try:
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_16)
                return value_16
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

def fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, local_t2p_l791_77a3dcc44d_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225"
    with state._heap.frame(state, (local_t2p_l791_77a3dcc44d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l791_77a3dcc44d_0.get()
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
                value_5 = local_t2p_l791_77a3dcc44d_0.get()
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
                    try:
                        value_11 = local_t2p_l791_77a3dcc44d_0.get()
                        if value_11.tag != 7:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                        if value_14.tag != 1:
                            raise PortableFault(1, None)
                        value_15 = value_14.cells[0].get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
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
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l791_77a3dcc44d_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_1ace6f09ebc9cd(value_21, _roots.operands[-1])
                value_23 = value_22 == 6
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l791_77a3dcc44d_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                        _stmt_stack[-1].append(value_27)
                        if value_27.tag != 6:
                            raise PortableFault(1, None)
                        value_28 = value_27.cells[0].get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_29)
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
                value_31 = local_t2p_l791_77a3dcc44d_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._read_tag_1ace6f09ebc9cd(value_34, _roots.operands[-1])
                value_36 = value_35 == 5
                if value_36:
                    try:
                        value_37 = local_t2p_l791_77a3dcc44d_0.get()
                        if value_37.tag != 7:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                        if value_40.tag != 5:
                            raise PortableFault(1, None)
                        value_41 = value_40.cells[2].get()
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
            try:
                value_42 = local_t2p_l791_77a3dcc44d_0.get()
                if value_42.tag != 7:
                    raise PortableFault(1, None)
                value_43 = value_42._read(0)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                value_46 = _storage._read_tag_1ace6f09ebc9cd(value_45, None)
                value_47 = value_46 == 11
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l791_77a3dcc44d_0.get()
                    if value_49.tag != 7:
                        raise PortableFault(1, None)
                    value_50 = value_49._read(0)
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_52 = (value_51._fields[5].get() if value_51._addressed & (1 << 5) else value_51._fields[5])
                    value_53 = _storage._read_tag_1ace6f09ebc9cd(value_52, None)
                    value_54 = value_53 == 10
                    value_48 = value_54
                value_55 = value_48
                if not value_48:
                    value_56 = local_t2p_l791_77a3dcc44d_0.get()
                    if value_56.tag != 7:
                        raise PortableFault(1, None)
                    value_57 = value_56._read(0)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_59 = (value_58._fields[5].get() if value_58._addressed & (1 << 5) else value_58._fields[5])
                    value_60 = _storage._read_tag_1ace6f09ebc9cd(value_59, None)
                    value_61 = value_60 == 8
                    value_55 = value_61
                return value_55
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

_linked_fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e = False
def fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e(state, local_t2p_l823_f61a35aebc_0, local_t2p_l824_24222d541b_1, local_t2p_l825_ee2860b1a6_2, local_t2p_l826_eb84f48600_3, local_t2p_l827_cb9fe9de61_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e"
    global _linked_fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e = True
    with state._heap.frame(state, (local_t2p_l823_f61a35aebc_0, local_t2p_l824_24222d541b_1, local_t2p_l825_ee2860b1a6_2, local_t2p_l826_eb84f48600_3, local_t2p_l827_cb9fe9de61_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        def value_10():
                            def invoke(argument0, argument1):
                                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_10()
                            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42), (state, ))
                        value_11 = _roots.keep(value_10())
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169.value = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0, argument1):
                                return unit_f3e69b8f1871.fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_15()
                            return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a.value = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(0.0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f(state, value_20, value_21, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(1.0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f(state, value_25, value_26, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l823_f61a35aebc_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("stack")
                _stmt_stack[-1].append(value_31)
                value_32 = state.global_t2p_rt_core_ts_stackGetter_106710____221d7eb169.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = state.global_t2p_rt_core_ts_stackSetter_106759____7e5aa9d76a.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_30, value_31, value_33, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_38 = local_t2p_l824_24222d541b_1.get()
                        value_39 = local_t2p_l825_ee2860b1a6_2.get()
                        value_40 = local_t2p_l826_eb84f48600_3.get()
                        value_41 = local_t2p_l827_cb9fe9de61_4.get()
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105194____15ea6e2a21(value_38, value_39, value_40, value_41)
                        local_t2p_l828_23cbb029ff_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l828_23cbb029ff_42)
                    value_45 = value_44
                local_t2p_l829_99e41982d7_45 = value_45
                _roots.scopes[-1].append(local_t2p_l829_99e41982d7_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e.get()
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l823_f61a35aebc_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l829_99e41982d7_45
                if not isinstance(value_47, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_47.check(state._heap, value_48, 1, "t2p: invalid weak-table handle")
                value_47.set_entry(value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784 = False
def fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784(state, local_t2p_l912_0f23a44815_0, local_t2p_l913_fad8ad5d81_1):
    "Generated function: fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784"
    global _linked_fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_symbolToPrimitive_121644__17d0f87784 = True
    with state._heap.frame(state, (local_t2p_l912_0f23a44815_0, local_t2p_l913_fad8ad5d81_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l912_0f23a44815_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("[Symbol.toPrimitive]")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c = False
def fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, local_t2p_l1008_bf0a245b94_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c"
    global _linked_fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c = True
    with state._heap.frame(state, (local_t2p_l1008_bf0a245b94_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1008_bf0a245b94_0.get()
                    value_3 = value_2.tag
                    local_t2p_l1009_59750beb02_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1009_59750beb02_3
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
                            value_7 = local_t2p_l1009_59750beb02_3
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
                                    value_9 = local_t2p_l1009_59750beb02_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1009_59750beb02_3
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
                                            nonlocal local_t2p_l1009_59750beb02_3
                                            with _roots.heap.statement_context:
                                                value_13 = local_t2p_l1009_59750beb02_3
                                                value_14 = value_13 == 3
                                                if value_14:
                                                    with _roots.heap.statement_context:
                                                        raise _Return("number")
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_15 = local_t2p_l1009_59750beb02_3
                                                        value_16 = value_15 == 5
                                                        if value_16:
                                                            with _roots.heap.statement_context:
                                                                raise _Return("string")
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_17 = local_t2p_l1009_59750beb02_3
                                                                value_18 = value_17 == 4
                                                                if value_18:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("string")
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_19 = local_t2p_l1009_59750beb02_3
                                                                        value_20 = value_19 == 6
                                                                        if value_20:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return("symbol")
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_21 = local_t2p_l1009_59750beb02_3
                                                                                value_22 = value_21 == 8
                                                                                if value_22:
                                                                                    def value_23():
                                                                                        nonlocal local_t2p_l1009_59750beb02_3
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return("bigint")
                                                                                    value_23()
                                                                                else:
                                                                                    def value_24():
                                                                                        nonlocal local_t2p_l1009_59750beb02_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_25 = local_t2p_l1009_59750beb02_3
                                                                                            value_26 = value_25 == 7
                                                                                            if value_26:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_27 = local_t2p_l1008_bf0a245b94_0.get()
                                                                                                    _stmt_stack[-1].append(value_27)
                                                                                                    value_28 = _Cell(value_27)
                                                                                                    _stmt_stack[-1].append(value_28)
                                                                                                    value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_28)
                                                                                                    if value_29:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            raise _Return("function")
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return("object")
                                                                                            else:
                                                                                                pass
                                                                                    value_24()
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

_linked_fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9 = False
def fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9(state, local_t2p_l1010_9d06159309_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9"
    global _linked_fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9 = True
    with state._heap.frame(state, (local_t2p_l1010_9d06159309_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1010_9d06159309_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l1010_9d06159309_0.get()
                        if value_5.tag != 3:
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
                value_7 = _Cell("t2p: a value the compiler types as number is not a number")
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

_linked_fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc = False
def fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1):
    "Generated function: fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc"
    global _linked_fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc = True
    with state._heap.frame(state, (local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1016_c31e294762_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                value_9 = value_8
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

def fn_t2p_rt_core_ts_digitsMultiplyAdd_139625__733d82413e(state, local_t2p_l1053_2918442e62_0, local_t2p_l1054_6d22659b4b_1, local_t2p_l1055_c754651b30_2):
    "Generated function: fn_t2p_rt_core_ts_digitsMultiplyAdd_139625__733d82413e"
    with state._heap.frame(state, (local_t2p_l1053_2918442e62_0, local_t2p_l1054_6d22659b4b_1, local_t2p_l1055_c754651b30_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l1056_07a6cac437_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l1056_07a6cac437_4)
                    value_7 = value_6
                local_t2p_l1057_38a370793d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1057_38a370793d_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l1055_c754651b30_2.get()
                local_t2p_l1058_45c2ad1b1e_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_11 = local_t2p_l1053_2918442e62_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_13 = len(value_12.cells)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    value_15 = float(value_14)
                    value_16 = value_15 - 1.0
                    local_t2p_l1059_28710943fe_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l1059_28710943fe_16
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
                            try:
                                value_21 = local_t2p_l1053_2918442e62_0.get()
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                value_23 = local_t2p_l1059_28710943fe_16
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
                                value_27 = local_t2p_l1054_6d22659b4b_1.get()
                                value_28 = value_26 * value_27
                                value_29 = local_t2p_l1058_45c2ad1b1e_9
                                value_30 = value_28 + value_29
                                local_t2p_l1060_b52a25be5c_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_32 = local_t2p_l1060_b52a25be5c_30
                                if 10.0 == 0.0:
                                    value_33 = float('nan')
                                else:
                                    try:
                                        value_33 = math.fmod(value_32, 10.0)
                                    except ValueError:
                                        value_33 = float('nan')
                                local_t2p_l1061_5e89641294_33 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l1057_38a370793d_7
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l1061_5e89641294_33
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
                                value_40 = local_t2p_l1060_b52a25be5c_30
                                value_41 = local_t2p_l1061_5e89641294_33
                                value_42 = value_40 - value_41
                                if 10.0 == 0.0:
                                    value_43 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, 10.0))
                                else:
                                    value_43 = value_42 / 10.0
                                local_t2p_l1058_45c2ad1b1e_9 = value_43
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
                                value_44 = local_t2p_l1059_28710943fe_16
                                value_45 = value_44 - 1.0
                                local_t2p_l1059_28710943fe_16 = value_45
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
                        value_46 = local_t2p_l1058_45c2ad1b1e_9
                        value_47 = value_46 > 0.0
                        value_48 = value_47
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_48:
                        break
                    try:
                        try:
                            value_49 = local_t2p_l1058_45c2ad1b1e_9
                            if 10.0 == 0.0:
                                value_50 = float('nan')
                            else:
                                try:
                                    value_50 = math.fmod(value_49, 10.0)
                                except ValueError:
                                    value_50 = float('nan')
                            local_t2p_l1062_6b4fc901c6_50 = value_50
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l1057_38a370793d_7
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l1062_6b4fc901c6_50
                            value_55 = value_53.capacity
                            try:
                                value_53.cells.append(_Cell(value_54))
                                value_56 = len(value_53.cells)
                                value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                if value_53.capacity != value_55:
                                    value_53.owner = object()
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
                            value_57 = local_t2p_l1058_45c2ad1b1e_9
                            value_58 = local_t2p_l1062_6b4fc901c6_50
                            value_59 = value_57 - value_58
                            if 10.0 == 0.0:
                                value_60 = float('nan') if value_59 == 0.0 or math.isnan(value_59) else math.copysign(float('inf'), value_59 * math.copysign(1.0, 10.0))
                            else:
                                value_60 = value_59 / 10.0
                            local_t2p_l1058_45c2ad1b1e_9 = value_60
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
                        value_61 = _Vector([], 0)
                        local_t2p_l1063_0832bcb60b_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l1063_0832bcb60b_61)
                    value_64 = value_63
                local_t2p_l1064_86bb99a3f7_64 = value_64
                _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_66 = local_t2p_l1057_38a370793d_7
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_68 = len(value_67.cells)
                    value_69 = int(value_68) & ((1 << 64) - 1)
                    value_70 = float(value_69)
                    value_71 = value_70 - 1.0
                    local_t2p_l1065_b6437e2bdf_71 = value_71
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_73 = local_t2p_l1065_b6437e2bdf_71
                            value_74 = value_73 >= 0.0
                            value_75 = value_74
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_75:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l1064_86bb99a3f7_64
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l1057_38a370793d_7
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l1065_b6437e2bdf_71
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_86 = local_t2p_l1065_b6437e2bdf_71
                                value_87 = value_86 - 1.0
                                local_t2p_l1065_b6437e2bdf_71 = value_87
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
                value_88 = local_t2p_l1064_86bb99a3f7_64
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

_linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16 = False
def fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16(state, local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1):
    "Generated function: fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16"
    global _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16 = True
    with state._heap.frame(state, (local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: BigInt.prototype.toLocaleString needs its ICU number format")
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

_linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499 = False
def fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499(state):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499"
    global _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l1131_ecf8788dfa_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_9)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l1131_ecf8788dfa_9
                            state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817.value = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l1131_ecf8788dfa_9
                            value_13 = value_12.tag
                            value_14 = value_13 == 7
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l1131_ecf8788dfa_9
                                    if value_15.tag != 7:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_17, value_18, value_22, value_23, value_24, value_25)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_27 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("constructor")
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1131_ecf8788dfa_9
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_28, value_29, value_31, value_32, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("toString")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("toString")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(0.0)
                            _stmt_stack[-1].append(value_40)
                            def value_41():
                                def invoke(argument0, argument1):
                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_41()
                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_bigintToStringMethod_1455_aa37fadf97), (state, ))
                            value_42 = _roots.keep(value_41())
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_39, value_40, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(True)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(True)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_37, value_38, value_45, value_46, value_47, value_48)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(0.0)
                            _stmt_stack[-1].append(value_54)
                            def value_55():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_55()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390), (state, ))
                            value_56 = _roots.keep(value_55())
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_53, value_54, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(True)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_51, value_52, value_59, value_60, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("toLocaleString")
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell("toLocaleString")
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(0.0)
                            _stmt_stack[-1].append(value_68)
                            def value_69():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_69()
                                return _Function(fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16, invoke, clone, state._function_code(fn_t2p_rt_core_ts_bigintToLocaleStringMetho_b3216c4f16), (state, ))
                            value_70 = _roots.keep(value_69())
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_67, value_68, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(False)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_65, value_66, value_73, value_74, value_75, value_76)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_78 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = "BigInt"
                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                            _stmt_stack[-1].append(value_84)
                            state._heap.poll()
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(False)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(False)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(True)
                            _stmt_stack[-1].append(value_88)
                            value_89 = fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_79, value_82, value_85, value_86, value_87, value_88)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_90 = state.global_t2p_rt_core_ts_bigintGlobalCache_138519__bfbdbba817.get()
                _roots.operands[0].append(value_90)
                return value_90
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

_linked_fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c = False
def fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c(state, local_t2p_l1229_d26f282504_0, local_t2p_l1230_61b738fa33_1, local_t2p_l1231_ab187d4a51_2) -> str:
    "Generated function: fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c"
    global _linked_fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_encodeUnits_158929____950fd0c77c = True
    with state._heap.frame(state, (local_t2p_l1229_d26f282504_0, local_t2p_l1230_61b738fa33_1, local_t2p_l1231_ab187d4a51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l1232_a20fc405fc_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l1232_a20fc405fc_4)
                    value_7 = value_6
                local_t2p_l1233_02930c609c_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    value_9 = local_t2p_l1230_61b738fa33_1.get()
                    local_t2p_l1234_31d2410eb2_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l1234_31d2410eb2_9
                            value_12 = local_t2p_l1231_ab187d4a51_2.get()
                            value_13 = value_11 < value_12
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
                                value_15 = local_t2p_l1229_d26f282504_0.get()
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_17 = local_t2p_l1234_31d2410eb2_9
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                local_t2p_l1235_32a929953e_20 = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l1236_b2972e2f1a_21 = 4096.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l1236_b2972e2f1a_21
                                            value_24 = value_23 >= 1.0
                                            value_25 = value_24
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_25:
                                            break
                                        try:
                                            def value_26():
                                                nonlocal local_t2p_l1234_31d2410eb2_9, local_t2p_l1235_32a929953e_20, local_t2p_l1236_b2972e2f1a_21
                                                with _roots.heap.statement_context:
                                                    value_27 = local_t2p_l1235_32a929953e_20
                                                    value_28 = local_t2p_l1236_b2972e2f1a_21
                                                    if value_28 == 0.0:
                                                        value_29 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, value_28))
                                                    else:
                                                        value_29 = value_27 / value_28
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_30)
                                                    local_t2p_l1237_51684aa8a9_31 = value_31
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l1233_02930c609c_7.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    if value_33 is None:
                                                        raise PortableFault(1, None)
                                                    value_34 = value_33.get()
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = local_t2p_l1237_51684aa8a9_31
                                                    value_36 = value_35 < 10.0
                                                    if value_36:
                                                        value_38 = local_t2p_l1237_51684aa8a9_31
                                                        value_39 = 48.0 + value_38
                                                        value_37 = value_39
                                                    else:
                                                        value_40 = local_t2p_l1237_51684aa8a9_31
                                                        value_41 = 87.0 + value_40
                                                        value_37 = value_41
                                                    value_42 = value_34.capacity
                                                    try:
                                                        value_34.cells.append(_Cell(value_37))
                                                        value_43 = len(value_34.cells)
                                                        value_34.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                                        if value_34.capacity != value_42:
                                                            value_34.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_44 = local_t2p_l1235_32a929953e_20
                                                    value_45 = local_t2p_l1237_51684aa8a9_31
                                                    value_46 = local_t2p_l1236_b2972e2f1a_21
                                                    value_47 = value_45 * value_46
                                                    value_48 = value_44 - value_47
                                                    local_t2p_l1235_32a929953e_20 = value_48
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_26()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_49():
                                                nonlocal local_t2p_l1234_31d2410eb2_9, local_t2p_l1235_32a929953e_20, local_t2p_l1236_b2972e2f1a_21
                                                try:
                                                    value_50 = local_t2p_l1236_b2972e2f1a_21
                                                    if 16.0 == 0.0:
                                                        value_51 = float('nan') if value_50 == 0.0 or math.isnan(value_50) else math.copysign(float('inf'), value_50 * math.copysign(1.0, 16.0))
                                                    else:
                                                        value_51 = value_50 / 16.0
                                                    local_t2p_l1236_b2972e2f1a_21 = value_51
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_49()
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
                                value_52 = local_t2p_l1234_31d2410eb2_9
                                value_53 = value_52 + 1.0
                                local_t2p_l1234_31d2410eb2_9 = value_53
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
                value_54 = local_t2p_l1233_02930c609c_7.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = 0.0
                if math.isnan(value_56):
                    value_56 = 0
                elif math.isinf(value_56):
                    value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                else:
                    value_56 = int(value_56)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = local_t2p_l1233_02930c609c_7.get()
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = len(value_59.cells)
                value_61 = int(value_60) & ((1 << 64) - 1)
                value_62 = float(value_61)
                value_63 = value_62
                if math.isnan(value_63):
                    value_63 = 0
                elif math.isinf(value_63):
                    value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                else:
                    value_63 = int(value_63)
                value_64 = int(value_63) & ((1 << 64) - 1)
                if value_57 < 0 or value_64 < value_57 or value_64 > len(value_55.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_65 = _roots.keep(bytearray())
                for value_66 in range(value_57, value_64):
                    value_67 = _roots.keep(value_55.cells[value_66].get())
                    if not (0 <= value_67 <= 65535) or int(value_67) != value_67:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_68 = int(value_67)
                    value_65.append(value_68 & 255)
                    value_65.append(value_68 >> 8)
                try:
                    value_69 = value_65.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8 = False
def fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8(state, local_t2p_l1340_856eb1152f_0, local_t2p_l1341_bd7abc058d_1):
    "Generated function: fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8"
    global _linked_fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8 = True
    with state._heap.frame(state, (local_t2p_l1340_856eb1152f_0, local_t2p_l1341_bd7abc058d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1340_856eb1152f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("endsWith")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1342_ce08cb95c6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1341_bd7abc058d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("endsWith")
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
                value_15 = local_t2p_l1341_bd7abc058d_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_162391____e2778af36f(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1343_5f626a2bcc_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1341_bd7abc058d_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1344_a1f778db97_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1344_a1f778db97_23
                value_26 = value_25.tag
                value_27 = value_26 == 0
                if value_27:
                    value_29 = local_t2p_l1342_ce08cb95c6_6
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_28 = value_33
                else:
                    value_34 = local_t2p_l1344_a1f778db97_23
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_35)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(0.0)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l1342_ce08cb95c6_6
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = len(value_40.cells)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    value_43 = float(value_42)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_37, value_38, value_44)
                    value_28 = value_45
                local_t2p_l1345_5857ac74f1_45 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l1342_ce08cb95c6_6
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1343_5f626a2bcc_18
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1345_5857ac74f1_45
                value_52 = local_t2p_l1343_5f626a2bcc_18
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = float(value_55)
                value_57 = value_51 - value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_unitsMatchAt_164089____4f7625298d(state, value_48, value_50, value_58)
                value_60 = value_59
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringTrim_169982____637f309952 = False
def fn_t2p_rt_core_ts_stringTrim_169982____637f309952(state, local_t2p_l1372_b4130465be_0, local_t2p_l1373_3dd7f02064_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrim_169982____637f309952"
    global _linked_fn_t2p_rt_core_ts_stringTrim_169982____637f309952, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringTrim_169982____637f309952:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringTrim_169982____637f309952 = True
    with state._heap.frame(state, (local_t2p_l1372_b4130465be_0, local_t2p_l1373_3dd7f02064_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1372_b4130465be_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("trim")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69(state, value_4, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583 = False
def fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583(state, local_t2p_l1417_99a0287a9e_0, local_t2p_l1418_902e7ed3e9_1):
    "Generated function: fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583"
    global _linked_fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583 = True
    with state._heap.frame(state, (local_t2p_l1417_99a0287a9e_0, local_t2p_l1418_902e7ed3e9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1417_99a0287a9e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1417_99a0287a9e_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("String.prototype.split called on null or undefined")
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1418_902e7ed3e9_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1419_3bca362783_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1419_3bca362783_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1418_902e7ed3e9_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1420_5cc24457d0_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1420_5cc24457d0_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1419_3bca362783_15
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("split")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1421_7a7f85c6ff_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1421_7a7f85c6ff_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1421_7a7f85c6ff_25
                value_28 = value_27.tag
                value_29 = value_28 != 0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l1421_7a7f85c6ff_25
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1419_3bca362783_15
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l1417_99a0287a9e_0.get()
                                value_35 = _Cell(value_34)
                                value_36 = local_t2p_l1420_5cc24457d0_20
                                value_37 = _Cell(value_36)
                                value_38 = _Vector([value_35, value_37], 2)
                                local_t2p_l1422_0c1ef68a4a_38 = _roots.bind(_Cell(value_38))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = _roots.keep(local_t2p_l1422_0c1ef68a4a_38)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_31, value_33, value_42)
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
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l1417_99a0287a9e_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("split")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_45, value_46)
                local_t2p_l1423_b61c97da51_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1420_5cc24457d0_20
                value_50 = value_49.tag
                value_51 = value_50 == 0
                if value_51:
                    value_52 = 4294967295.0
                else:
                    value_53 = local_t2p_l1420_5cc24457d0_20
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_54)
                    value_52 = value_55
                local_t2p_l1424_668479c746_55 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_57 = local_t2p_l1419_3bca362783_15
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_58)
                        value_60 = value_59.encode('utf-16-le')
                        def value_61(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_62 = _roots.keep(value_61(value_60))
                        local_t2p_l1425_1dcc05f7da_62 = _roots.bind(_Cell(value_62))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l1425_1dcc05f7da_62)
                    value_65 = value_64
                local_t2p_l1426_ff7fc8d328_65 = value_65
                _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_67 = _Vector([], 0)
                        local_t2p_l1427_6d872f23b1_67 = _roots.bind(_Cell(value_67))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l1427_6d872f23b1_67)
                    value_70 = value_69
                local_t2p_l1428_22cf8ad1d7_70 = value_70
                _roots.scopes[-1].append(local_t2p_l1428_22cf8ad1d7_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l1424_668479c746_55
                value_73 = value_72 == 0.0
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l1428_22cf8ad1d7_70
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_75)
                        _stmt_stack[-1].append(value_76)
                        _roots.operands[0].append(value_76)
                        return value_76
                    except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l1419_3bca362783_15
                value_78 = value_77.tag
                value_79 = value_78 == 0
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l1428_22cf8ad1d7_70
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l1423_b61c97da51_47
                        value_83 = value_82
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        value_85 = value_81.capacity
                        try:
                            value_81.cells.append(_Cell(value_84))
                            value_86 = len(value_81.cells)
                            value_81.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                            if value_81.capacity != value_85:
                                value_81.owner = object()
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
                        value_87 = local_t2p_l1428_22cf8ad1d7_70
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_88)
                        _stmt_stack[-1].append(value_89)
                        _roots.operands[0].append(value_89)
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_90 = local_t2p_l1423_b61c97da51_47
                        value_91 = value_90.encode('utf-16-le')
                        def value_92(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_93 = value_92(value_91)
                        local_t2p_l1429_2adeb15a29_93 = _roots.bind(_Cell(value_93))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = _roots.keep(local_t2p_l1429_2adeb15a29_93)
                    value_96 = value_95
                local_t2p_l1430_1111e09a5c_96 = value_96
                _roots.scopes[-1].append(local_t2p_l1430_1111e09a5c_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l1426_ff7fc8d328_65
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                _stmt_stack[-1].append(value_99)
                value_100 = len(value_99.cells)
                value_101 = int(value_100) & ((1 << 64) - 1)
                value_102 = float(value_101)
                value_103 = value_102 == 0.0
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l1424_668479c746_55
                        value_105 = local_t2p_l1430_1111e09a5c_96
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = len(value_106.cells)
                        value_108 = int(value_107) & ((1 << 64) - 1)
                        value_109 = float(value_108)
                        value_110 = value_104 < value_109
                        if value_110:
                            value_112 = local_t2p_l1424_668479c746_55
                            value_111 = value_112
                        else:
                            value_113 = local_t2p_l1430_1111e09a5c_96
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = len(value_114.cells)
                            value_116 = int(value_115) & ((1 << 64) - 1)
                            value_117 = float(value_116)
                            value_111 = value_117
                        local_t2p_l1431_9c67c33386_117 = value_111
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            local_t2p_l1432_f66f0d12da_118 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_120 = local_t2p_l1432_f66f0d12da_118
                                    value_121 = local_t2p_l1431_9c67c33386_117
                                    value_122 = value_120 < value_121
                                    value_123 = value_122
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_123:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_124 = local_t2p_l1428_22cf8ad1d7_70
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l1430_1111e09a5c_96
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l1432_f66f0d12da_118
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = local_t2p_l1432_f66f0d12da_118
                                        value_131 = value_130 + 1.0
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_127, value_129, value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = value_125.capacity
                                        try:
                                            value_125.cells.append(_Cell(value_133))
                                            value_135 = len(value_125.cells)
                                            value_125.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                            if value_125.capacity != value_134:
                                                value_125.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_136 = local_t2p_l1432_f66f0d12da_118
                                        value_137 = value_136 + 1.0
                                        local_t2p_l1432_f66f0d12da_118 = value_137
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
                        value_138 = local_t2p_l1428_22cf8ad1d7_70
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_139)
                        _stmt_stack[-1].append(value_140)
                        _roots.operands[0].append(value_140)
                        return value_140
                    except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l1430_1111e09a5c_96
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                _stmt_stack[-1].append(value_142)
                value_143 = len(value_142.cells)
                value_144 = int(value_143) & ((1 << 64) - 1)
                value_145 = float(value_144)
                value_146 = value_145 == 0.0
                if value_146:
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l1428_22cf8ad1d7_70
                        if value_147 is None:
                            raise PortableFault(1, None)
                        value_148 = value_147.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l1423_b61c97da51_47
                        value_150 = value_149
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                        _stmt_stack[-1].append(value_151)
                        value_152 = value_148.capacity
                        try:
                            value_148.cells.append(_Cell(value_151))
                            value_153 = len(value_148.cells)
                            value_148.capacity = value_152 if value_153 <= value_152 else max(value_153, max(1, value_152 * 2))
                            if value_148.capacity != value_152:
                                value_148.owner = object()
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
                        value_154 = local_t2p_l1428_22cf8ad1d7_70
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        _roots.operands[0].append(value_156)
                        return value_156
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1433_0edc1c16a8_156 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l1430_1111e09a5c_96
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l1426_ff7fc8d328_65
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(0.0)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_159, value_161, value_162)
                local_t2p_l1434_1598aff987_163 = value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_165 = local_t2p_l1434_1598aff987_163
                        value_166 = value_165 >= 0.0
                        value_167 = value_166
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_167:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_168 = local_t2p_l1428_22cf8ad1d7_70
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168.get()
                            _stmt_stack[-1].append(value_169)
                            value_170 = local_t2p_l1430_1111e09a5c_96
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l1433_0edc1c16a8_156
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l1434_1598aff987_163
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_171, value_173, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = value_169.capacity
                            try:
                                value_169.cells.append(_Cell(value_176))
                                value_178 = len(value_169.cells)
                                value_169.capacity = value_177 if value_178 <= value_177 else max(value_178, max(1, value_177 * 2))
                                if value_169.capacity != value_177:
                                    value_169.owner = object()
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
                            value_179 = local_t2p_l1428_22cf8ad1d7_70
                            if value_179 is None:
                                raise PortableFault(1, None)
                            value_180 = value_179.get()
                            _stmt_stack[-1].append(value_180)
                            value_181 = len(value_180.cells)
                            value_182 = int(value_181) & ((1 << 64) - 1)
                            value_183 = float(value_182)
                            value_184 = local_t2p_l1424_668479c746_55
                            value_185 = value_183 == value_184
                            if value_185:
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l1428_22cf8ad1d7_70
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    _roots.operands[0].append(value_188)
                                    return value_188
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_189 = local_t2p_l1434_1598aff987_163
                            value_190 = local_t2p_l1426_ff7fc8d328_65
                            if value_190 is None:
                                raise PortableFault(1, None)
                            value_191 = value_190.get()
                            value_192 = len(value_191.cells)
                            value_193 = int(value_192) & ((1 << 64) - 1)
                            value_194 = float(value_193)
                            value_195 = value_189 + value_194
                            local_t2p_l1433_0edc1c16a8_156 = value_195
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_196 = local_t2p_l1430_1111e09a5c_96
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l1426_ff7fc8d328_65
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = local_t2p_l1433_0edc1c16a8_156
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_197, value_199, value_201)
                            local_t2p_l1434_1598aff987_163 = value_202
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_203 = local_t2p_l1428_22cf8ad1d7_70
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203.get()
                _stmt_stack[-1].append(value_204)
                value_205 = local_t2p_l1430_1111e09a5c_96
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = local_t2p_l1433_0edc1c16a8_156
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l1430_1111e09a5c_96
                if value_209 is None:
                    raise PortableFault(1, None)
                value_210 = value_209.get()
                _stmt_stack[-1].append(value_210)
                value_211 = len(value_210.cells)
                value_212 = int(value_211) & ((1 << 64) - 1)
                value_213 = float(value_212)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_206, value_208, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = value_204.capacity
                try:
                    value_204.cells.append(_Cell(value_215))
                    value_217 = len(value_204.cells)
                    value_204.capacity = value_216 if value_217 <= value_216 else max(value_217, max(1, value_216 * 2))
                    if value_204.capacity != value_216:
                        value_204.owner = object()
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
                value_218 = local_t2p_l1428_22cf8ad1d7_70
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_219)
                _stmt_stack[-1].append(value_220)
                _roots.operands[0].append(value_220)
                return value_220
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_caseNotYet_182430____ac83b28bd0(state, local_t2p_l1551_ca47dee3aa_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseNotYet_182430____ac83b28bd0"
    with state._heap.frame(state, (local_t2p_l1551_ca47dee3aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1551_ca47dee3aa_0.get()
                value_3 = value_2 < 384.0
                if value_3:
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
                value_4 = local_t2p_l1551_ca47dee3aa_0.get()
                value_5 = value_4 <= 687.0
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
                value_6 = local_t2p_l1551_ca47dee3aa_0.get()
                value_7 = value_6 == 837.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_10 = value_9 >= 880.0
                    value_11 = value_10
                    if value_10:
                        value_12 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_13 = value_12 <= 901.0
                        value_11 = value_13
                    value_14 = value_11
                    if value_11:
                        value_15 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_16 = value_15 != 885.0
                        value_14 = value_16
                    value_17 = value_14
                    if value_14:
                        value_18 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_19 = value_18 != 894.0
                        value_17 = value_19
                    value_20 = value_17
                    if value_17:
                        value_21 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_22 = value_21 != 900.0
                        value_20 = value_22
                    value_23 = value_20
                    if value_20:
                        value_24 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_25 = value_24 != 901.0
                        value_23 = value_25
                    value_8 = value_23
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
                value_26 = local_t2p_l1551_ca47dee3aa_0.get()
                value_27 = value_26 >= 975.0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_30 = value_29 <= 1023.0
                    value_28 = value_30
                if value_28:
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
                value_31 = local_t2p_l1551_ca47dee3aa_0.get()
                value_32 = value_31 >= 1328.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_35 = value_34 <= 1423.0
                    value_33 = value_35
                if value_33:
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
                value_36 = local_t2p_l1551_ca47dee3aa_0.get()
                value_37 = value_36 >= 4256.0
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_40 = value_39 <= 4351.0
                    value_38 = value_40
                if value_38:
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
                value_41 = local_t2p_l1551_ca47dee3aa_0.get()
                value_42 = value_41 >= 5024.0
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_45 = value_44 <= 5117.0
                    value_43 = value_45
                if value_43:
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
                value_46 = local_t2p_l1551_ca47dee3aa_0.get()
                value_47 = value_46 >= 7296.0
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_50 = value_49 <= 7359.0
                    value_48 = value_50
                if value_48:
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
                value_51 = local_t2p_l1551_ca47dee3aa_0.get()
                value_52 = value_51 >= 7424.0
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_55 = value_54 <= 8191.0
                    value_53 = value_55
                if value_53:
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
                value_56 = local_t2p_l1551_ca47dee3aa_0.get()
                value_57 = value_56 >= 8486.0
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_60 = value_59 <= 8580.0
                    value_58 = value_60
                value_61 = value_58
                if value_58:
                    value_62 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_63 = value_62 <= 8499.0
                    value_64 = value_63
                    if not value_63:
                        value_65 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_66 = value_65 == 8526.0
                        value_64 = value_66
                    value_67 = value_64
                    if not value_64:
                        value_68 = local_t2p_l1551_ca47dee3aa_0.get()
                        value_69 = value_68 >= 8544.0
                        value_67 = value_69
                    value_61 = value_67
                if value_61:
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
                value_70 = local_t2p_l1551_ca47dee3aa_0.get()
                value_71 = value_70 >= 9398.0
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_74 = value_73 <= 9449.0
                    value_72 = value_74
                if value_72:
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
                value_75 = local_t2p_l1551_ca47dee3aa_0.get()
                value_76 = value_75 >= 11264.0
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_79 = value_78 <= 11567.0
                    value_77 = value_79
                if value_77:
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
                value_80 = local_t2p_l1551_ca47dee3aa_0.get()
                value_81 = value_80 >= 42560.0
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_84 = value_83 <= 42655.0
                    value_82 = value_84
                if value_82:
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
                value_85 = local_t2p_l1551_ca47dee3aa_0.get()
                value_86 = value_85 >= 42786.0
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_89 = value_88 <= 43007.0
                    value_87 = value_89
                if value_87:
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
                value_90 = local_t2p_l1551_ca47dee3aa_0.get()
                value_91 = value_90 >= 43824.0
                value_92 = value_91
                if value_91:
                    value_93 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_94 = value_93 <= 43967.0
                    value_92 = value_94
                if value_92:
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
                value_95 = local_t2p_l1551_ca47dee3aa_0.get()
                value_96 = value_95 >= 64256.0
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_99 = value_98 <= 64279.0
                    value_97 = value_99
                if value_97:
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
                value_100 = local_t2p_l1551_ca47dee3aa_0.get()
                value_101 = value_100 >= 66560.0
                value_102 = value_101
                if value_101:
                    value_103 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_104 = value_103 <= 66815.0
                    value_102 = value_104
                if value_102:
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
                value_105 = local_t2p_l1551_ca47dee3aa_0.get()
                value_106 = value_105 >= 66928.0
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_109 = value_108 <= 67007.0
                    value_107 = value_109
                if value_107:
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
                value_110 = local_t2p_l1551_ca47dee3aa_0.get()
                value_111 = value_110 >= 68736.0
                value_112 = value_111
                if value_111:
                    value_113 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_114 = value_113 <= 68863.0
                    value_112 = value_114
                if value_112:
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
                value_115 = local_t2p_l1551_ca47dee3aa_0.get()
                value_116 = value_115 >= 71840.0
                value_117 = value_116
                if value_116:
                    value_118 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_119 = value_118 <= 71903.0
                    value_117 = value_119
                if value_117:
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
                value_120 = local_t2p_l1551_ca47dee3aa_0.get()
                value_121 = value_120 >= 93760.0
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_124 = value_123 <= 93823.0
                    value_122 = value_124
                if value_122:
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
            try:
                value_125 = local_t2p_l1551_ca47dee3aa_0.get()
                value_126 = value_125 >= 125184.0
                value_127 = value_126
                if value_126:
                    value_128 = local_t2p_l1551_ca47dee3aa_0.get()
                    value_129 = value_128 <= 125259.0
                    value_127 = value_129
                return value_127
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

_linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4 = False
def fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4(state, local_t2p_l1614_dc3e676bc8_0, local_t2p_l1615_5019fb7d16_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4 = True
    with state._heap.frame(state, (local_t2p_l1614_dc3e676bc8_0, local_t2p_l1615_5019fb7d16_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1614_dc3e676bc8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1(state, value_4, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c = False
def fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c(state, local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c"
    global _linked_fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_joinElements_194121____d7ec36388c = True
    with state._heap.frame(state, (local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1651_c6cff4643a_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1652_9702237bc9_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l1652_9702237bc9_3
                            value_6 = local_t2p_l1649_35b3f8847f_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l1652_9702237bc9_3
                                    value_14 = value_13 > 0.0
                                    if value_14:
                                        def value_15():
                                            nonlocal local_t2p_l1651_c6cff4643a_2, local_t2p_l1652_9702237bc9_3
                                            try:
                                                value_16 = local_t2p_l1651_c6cff4643a_2
                                                value_17 = local_t2p_l1650_2056037574_1.get()
                                                value_18 = value_16 + value_17
                                                local_t2p_l1651_c6cff4643a_2 = value_18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_15()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_19 = local_t2p_l1649_35b3f8847f_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l1652_9702237bc9_3
                                    value_22 = value_21
                                    if math.isnan(value_22):
                                        value_22 = 0
                                    elif math.isinf(value_22):
                                        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                    else:
                                        value_22 = int(value_22)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    if value_23 < 0 or value_23 >= len(value_20.cells):
                                        raise PortableFault(1, None)
                                    value_24 = value_20.cells[value_23].get()
                                    local_t2p_l1653_8a65f493a7_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l1653_8a65f493a7_24.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = value_26.tag
                                    value_28 = value_27 != 0
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l1653_8a65f493a7_24.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = value_30.tag
                                        value_32 = value_31 != 1
                                        value_29 = value_32
                                    if value_29:
                                        def value_33():
                                            nonlocal local_t2p_l1651_c6cff4643a_2, local_t2p_l1652_9702237bc9_3
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l1651_c6cff4643a_2
                                                value_35 = local_t2p_l1653_8a65f493a7_24.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_36)
                                                value_38 = value_34 + value_37
                                                local_t2p_l1651_c6cff4643a_2 = value_38
                                        value_33()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_39 = local_t2p_l1652_9702237bc9_3
                                value_40 = value_39 + 1.0
                                local_t2p_l1652_9702237bc9_3 = value_40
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
                value_41 = local_t2p_l1651_c6cff4643a_2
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

_linked_fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8 = False
def fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8(state, local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8"
    global _linked_fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8 = True
    with state._heap.frame(state, (local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1792_aca0c38372_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1794_f965f68674_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1793_b2f3ee854f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1795_d9fa071600_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1795_d9fa071600_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1795_d9fa071600_10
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
                value_15 = local_t2p_l1793_b2f3ee854f_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1796_098da13589_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1796_098da13589_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1797_583abe6cce_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l1797_583abe6cce_19
                            value_22 = local_t2p_l1794_f965f68674_5
                            value_23 = value_21 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1795_d9fa071600_10
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1796_098da13589_18
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_29 = local_t2p_l1792_aca0c38372_0.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l1797_583abe6cce_19
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_30, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l1797_583abe6cce_19
                                        value_36 = value_35
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        state._heap.poll()
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = local_t2p_l1792_aca0c38372_0.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _roots.keep(_Vector([value_34, value_38, value_40], 3))
                                        local_t2p_l1798_f92d3c0738_41 = _roots.bind(_Cell(value_41))
                                    value_43 = _roots.keep(local_t2p_l1798_f92d3c0738_41)
                                    value_44 = value_43
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_26, value_28, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l1797_583abe6cce_19
                                        value_50 = value_49
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
                                        _stmt_stack[-1].append(value_51)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_51)
                                        return value_51
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_52 = local_t2p_l1797_583abe6cce_19
                                value_53 = value_52 + 1.0
                                local_t2p_l1797_583abe6cce_19 = value_53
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
                value_54 = -(1.0)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                _stmt_stack[-1].append(value_56)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_arrayShift_208356____6af0071166 = False
def fn_t2p_rt_core_ts_arrayShift_208356____6af0071166(state, local_t2p_l1862_6ea945241b_0, local_t2p_l1863_e76151f006_1):
    "Generated function: fn_t2p_rt_core_ts_arrayShift_208356____6af0071166"
    global _linked_fn_t2p_rt_core_ts_arrayShift_208356____6af0071166, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayShift_208356____6af0071166:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayShift_208356____6af0071166 = True
    with state._heap.frame(state, (local_t2p_l1862_6ea945241b_0, local_t2p_l1863_e76151f006_1,)) as _roots:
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
                        value_5 = local_t2p_l1862_6ea945241b_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l1864_a067946e3c_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l1864_a067946e3c_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1865_3054ec7dc7_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1865_3054ec7dc7_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1865_3054ec7dc7_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_20)
                local_t2p_l1866_e0aae943ee_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1866_e0aae943ee_21
                value_24 = value_23 < 0.0
                if value_24:
                    try:
                        local_t2p_l1866_e0aae943ee_21 = 0.0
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
                value_25 = local_t2p_l1866_e0aae943ee_21
                value_26 = value_25 > 9007199254740991.0
                if value_26:
                    try:
                        local_t2p_l1866_e0aae943ee_21 = 9007199254740991.0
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
                value_27 = local_t2p_l1866_e0aae943ee_21
                value_28 = value_27 == 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1865_3054ec7dc7_14
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("length")
                        _stmt_stack[-1].append(value_31)
                        value_32 = 0.0
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        state._heap.poll()
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_30, value_31, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_36)
                        state._heap.poll()
                        _roots.operands[0].append(value_36)
                        return value_36
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l1865_3054ec7dc7_14
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l1867_e9ac9d80de_40 = value_40
                _roots.scopes[-1].append(local_t2p_l1867_e9ac9d80de_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1865_3054ec7dc7_14
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1866_e0aae943ee_21
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(0.0)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(1.0)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayMoveTail_207410____9e07e5f834(state, value_43, value_45, value_46, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l1865_3054ec7dc7_14
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("length")
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1866_e0aae943ee_21
                value_54 = value_53 - 1.0
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                _stmt_stack[-1].append(value_56)
                state._heap.poll()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_51, value_52, value_57)
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l1867_e9ac9d80de_40
                _roots.operands[0].append(value_59)
                return value_59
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

_linked_fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c = False
def fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c(state, local_t2p_l1868_f25c87dba6_0, local_t2p_l1869_cfd063d77a_1):
    "Generated function: fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c"
    global _linked_fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c = True
    with state._heap.frame(state, (local_t2p_l1868_f25c87dba6_0, local_t2p_l1869_cfd063d77a_1,)) as _roots:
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
                        value_5 = local_t2p_l1868_f25c87dba6_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l1870_dd6130e573_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l1870_dd6130e573_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1871_31683406bd_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1871_31683406bd_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1871_31683406bd_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_20)
                local_t2p_l1872_ea13bd2ce0_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1872_ea13bd2ce0_21
                value_24 = value_23 < 0.0
                if value_24:
                    try:
                        local_t2p_l1872_ea13bd2ce0_21 = 0.0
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
                value_25 = local_t2p_l1872_ea13bd2ce0_21
                value_26 = value_25 > 9007199254740991.0
                if value_26:
                    try:
                        local_t2p_l1872_ea13bd2ce0_21 = 9007199254740991.0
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
                value_27 = local_t2p_l1869_cfd063d77a_1.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 > 0.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1872_ea13bd2ce0_21
                        value_34 = local_t2p_l1869_cfd063d77a_1.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = len(value_35.cells)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        value_38 = float(value_37)
                        value_39 = value_33 + value_38
                        value_40 = value_39 > 9007199254740991.0
                        if value_40:
                            _stmt_stack.append([])
                            try:
                                value_41 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_41)
                                _stmt_stack[-1].append(value_42)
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
                        value_43 = local_t2p_l1871_31683406bd_14
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l1872_ea13bd2ce0_21
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(0.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(0.0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1869_cfd063d77a_1.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = float(value_52)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayMoveTail_207410____9e07e5f834(state, value_44, value_46, value_47, value_48, value_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            local_t2p_l1873_5d89422a0c_55 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_57 = local_t2p_l1873_5d89422a0c_55
                                    value_58 = local_t2p_l1869_cfd063d77a_1.get()
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    value_60 = len(value_59.cells)
                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                    value_62 = float(value_61)
                                    value_63 = value_57 < value_62
                                    value_64 = value_63
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_64:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l1871_31683406bd_14
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l1873_5d89422a0c_55
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l1869_cfd063d77a_1.get()
                                        _stmt_stack[-1].append(value_69)
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l1873_5d89422a0c_55
                                        value_72 = value_71
                                        if math.isnan(value_72):
                                            value_72 = 0
                                        elif math.isinf(value_72):
                                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                        else:
                                            value_72 = int(value_72)
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        if value_73 < 0 or value_73 >= len(value_70.cells):
                                            raise PortableFault(1, None)
                                        value_74 = value_70.cells[value_73].get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b(state, value_66, value_68, value_75)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_77 = local_t2p_l1873_5d89422a0c_55
                                        value_78 = value_77 + 1.0
                                        local_t2p_l1873_5d89422a0c_55 = value_78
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
                value_79 = local_t2p_l1871_31683406bd_14
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("length")
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l1872_ea13bd2ce0_21
                value_83 = local_t2p_l1869_cfd063d77a_1.get()
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                value_88 = value_82 + value_87
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
                _stmt_stack[-1].append(value_90)
                state._heap.poll()
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_80, value_81, value_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l1872_ea13bd2ce0_21
                value_94 = local_t2p_l1869_cfd063d77a_1.get()
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = len(value_95.cells)
                value_97 = int(value_96) & ((1 << 64) - 1)
                value_98 = float(value_97)
                value_99 = value_93 + value_98
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                _stmt_stack[-1].append(value_101)
                state._heap.poll()
                _roots.operands[0].append(value_101)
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

_linked_fn_t2p_rt_core_ts_sortWork_226462____064b98bed3 = False
def fn_t2p_rt_core_ts_sortWork_226462____064b98bed3(state, local_t2p_l2038_28969877e9_0, local_t2p_l2039_f8881fe749_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortWork_226462____064b98bed3"
    global _linked_fn_t2p_rt_core_ts_sortWork_226462____064b98bed3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_sortWork_226462____064b98bed3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_sortWork_226462____064b98bed3 = True
    with state._heap.frame(state, (local_t2p_l2038_28969877e9_0, local_t2p_l2039_f8881fe749_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2038_28969877e9_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                local_t2p_l2040_d7a048bb7f_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2040_d7a048bb7f_7
                value_10 = value_9 < 2.0
                if value_10:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2038_28969877e9_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2039_f8881fe749_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l2040_d7a048bb7f_7
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l2041_07167ea18e_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l2041_07167ea18e_14)
                            value_17 = value_16
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l2042_9a17d679af_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l2042_9a17d679af_18)
                            value_21 = value_20
                        with _roots.heap.scope_context:
                            try:
                                value_22 = _Vector([], 0)
                                local_t2p_l2043_6d6c4dfcc7_22 = _roots.bind(_Cell(value_22))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l2043_6d6c4dfcc7_22)
                            value_25 = value_24
                        value_26 = state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.get()
                        value_27 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_213622____071275783a(value_11, value_12, value_13, value_17, value_21, value_25, 0.0, value_26))
                        local_t2p_l2044_452e0118f2_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l2044_452e0118f2_27)
                    value_30 = value_29
                local_t2p_l2045_ad1b40c91f_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2040_d7a048bb7f_7
                value_33 = value_32 <= 15.0
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2045_ad1b40c91f_30.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(0.0)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(0.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2040_d7a048bb7f_7
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782(state, value_35, value_36, value_37, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                local_t2p_l2046_ee3d8f2565_40 = 1.0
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
                        value_42 = local_t2p_l2040_d7a048bb7f_7
                        value_43 = local_t2p_l2046_ee3d8f2565_40
                        if value_43 == 0.0:
                            value_44 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, value_43))
                        else:
                            value_44 = value_42 / value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_374827____53837ef41e(state, value_45)
                        value_47 = value_46 >= 64.0
                        value_48 = value_47
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_48:
                        break
                    try:
                        try:
                            value_49 = local_t2p_l2046_ee3d8f2565_40
                            value_50 = value_49 * 2.0
                            local_t2p_l2046_ee3d8f2565_40 = value_50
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
                local_t2p_l2047_e24c85f04c_50 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2048_d7dbde51e2_51 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = local_t2p_l2040_d7a048bb7f_7
                local_t2p_l2049_64bdd6372b_53 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_55 = local_t2p_l2049_64bdd6372b_53
                        value_56 = value_55 != 0.0
                        value_57 = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_57:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l2045_ad1b40c91f_30.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2048_d7dbde51e2_51
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l2048_d7dbde51e2_51
                            value_63 = local_t2p_l2049_64bdd6372b_53
                            value_64 = value_62 + value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d(state, value_59, value_61, value_65)
                            local_t2p_l2050_4153e5699b_66 = value_66
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_68 = local_t2p_l2047_e24c85f04c_50
                            value_69 = local_t2p_l2040_d7a048bb7f_7
                            value_70 = value_68 + value_69
                            local_t2p_l2047_e24c85f04c_50 = value_70
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l2047_e24c85f04c_50
                            value_72 = local_t2p_l2046_ee3d8f2565_40
                            if value_72 == 0.0:
                                value_73 = float('nan') if value_71 == 0.0 or math.isnan(value_71) else math.copysign(float('inf'), value_71 * math.copysign(1.0, value_72))
                            else:
                                value_73 = value_71 / value_72
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_374827____53837ef41e(state, value_74)
                            local_t2p_l2051_e7ca4a2013_75 = value_75
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_77 = local_t2p_l2047_e24c85f04c_50
                            value_78 = local_t2p_l2051_e7ca4a2013_75
                            value_79 = local_t2p_l2046_ee3d8f2565_40
                            value_80 = value_78 * value_79
                            value_81 = value_77 - value_80
                            local_t2p_l2047_e24c85f04c_50 = value_81
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l2050_4153e5699b_66
                            value_83 = local_t2p_l2051_e7ca4a2013_75
                            value_84 = value_82 < value_83
                            if value_84:
                                try:
                                    value_85 = local_t2p_l2051_e7ca4a2013_75
                                    local_t2p_l2052_3fc2f58468_85 = value_85
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l2049_64bdd6372b_53
                                    value_88 = local_t2p_l2052_3fc2f58468_85
                                    value_89 = value_87 < value_88
                                    if value_89:
                                        def value_90():
                                            nonlocal local_t2p_l2040_d7a048bb7f_7, local_t2p_l2046_ee3d8f2565_40, local_t2p_l2047_e24c85f04c_50, local_t2p_l2048_d7dbde51e2_51, local_t2p_l2049_64bdd6372b_53, local_t2p_l2050_4153e5699b_66, local_t2p_l2051_e7ca4a2013_75, local_t2p_l2052_3fc2f58468_85
                                            try:
                                                value_91 = local_t2p_l2049_64bdd6372b_53
                                                local_t2p_l2052_3fc2f58468_85 = value_91
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_90()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l2045_ad1b40c91f_30.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l2048_d7dbde51e2_51
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l2048_d7dbde51e2_51
                                    value_97 = local_t2p_l2050_4153e5699b_66
                                    value_98 = value_96 + value_97
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l2048_d7dbde51e2_51
                                    value_101 = local_t2p_l2052_3fc2f58468_85
                                    value_102 = value_100 + value_101
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_de618a50001c.fn_t2p_rt_core_ts_sortBinaryInsertion_21472_4fb72be782(state, value_93, value_95, value_99, value_103)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_105 = local_t2p_l2052_3fc2f58468_85
                                    local_t2p_l2050_4153e5699b_66 = value_105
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
                            value_106 = local_t2p_l2045_ad1b40c91f_30.get()
                            _stmt_stack[-1].append(value_106)
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = (value_107._fields[6].get() if value_107._addressed & (1 << 6) else value_107._fields[6])
                            value_109 = value_108 > 0.0
                            if value_109:
                                try:
                                    value_110 = local_t2p_l2045_ad1b40c91f_30.get()
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    value_112 = (value_111._fields[6].get() if value_111._addressed & (1 << 6) else value_111._fields[6])
                                    value_113 = value_112 - 1.0
                                    local_t2p_l2053_417bc2a860_113 = value_113
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l2045_ad1b40c91f_30.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l2045_ad1b40c91f_30.get()
                                    _stmt_stack[-1].append(value_117)
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                                    _stmt_stack[-1].append(value_119)
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = local_t2p_l2053_417bc2a860_113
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
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l2045_ad1b40c91f_30.get()
                                    _stmt_stack[-1].append(value_126)
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
                                    _stmt_stack[-1].append(value_128)
                                    if value_128 is None:
                                        raise PortableFault(1, None)
                                    value_129 = value_128.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l2053_417bc2a860_113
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
                                    value_135 = local_t2p_l2050_4153e5699b_66
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sortPower_226112____962594e777(state, value_116, value_125, value_134, value_136)
                                    local_t2p_l2054_6957ba8b43_137 = value_137
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_139 = local_t2p_l2045_ad1b40c91f_30.get()
                                            if value_139 is None:
                                                raise PortableFault(1, None)
                                            value_140 = value_139.get()
                                            value_141 = (value_140._fields[6].get() if value_140._addressed & (1 << 6) else value_140._fields[6])
                                            value_142 = value_141 > 1.0
                                            value_143 = value_142
                                            if value_142:
                                                value_144 = local_t2p_l2045_ad1b40c91f_30.get()
                                                if value_144 is None:
                                                    raise PortableFault(1, None)
                                                value_145 = value_144.get()
                                                value_146 = (value_145._fields[5].get() if value_145._addressed & (1 << 5) else value_145._fields[5])
                                                if value_146 is None:
                                                    raise PortableFault(1, None)
                                                value_147 = value_146.get()
                                                value_148 = local_t2p_l2045_ad1b40c91f_30.get()
                                                if value_148 is None:
                                                    raise PortableFault(1, None)
                                                value_149 = value_148.get()
                                                value_150 = (value_149._fields[6].get() if value_149._addressed & (1 << 6) else value_149._fields[6])
                                                value_151 = value_150 - 2.0
                                                value_152 = value_151
                                                if math.isnan(value_152):
                                                    value_152 = 0
                                                elif math.isinf(value_152):
                                                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                                else:
                                                    value_152 = int(value_152)
                                                value_153 = int(value_152) & ((1 << 64) - 1)
                                                if value_153 < 0 or value_153 >= len(value_147.cells):
                                                    raise PortableFault(1, None)
                                                value_154 = value_147.cells[value_153].get()
                                                value_155 = local_t2p_l2054_6957ba8b43_137
                                                value_156 = value_154 > value_155
                                                value_143 = value_156
                                            value_157 = value_143
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_157:
                                            break
                                        try:
                                            def value_158():
                                                nonlocal local_t2p_l2040_d7a048bb7f_7, local_t2p_l2046_ee3d8f2565_40, local_t2p_l2047_e24c85f04c_50, local_t2p_l2048_d7dbde51e2_51, local_t2p_l2049_64bdd6372b_53, local_t2p_l2050_4153e5699b_66, local_t2p_l2051_e7ca4a2013_75, local_t2p_l2053_417bc2a860_113, local_t2p_l2054_6957ba8b43_137
                                                with _roots.heap.statement_context:
                                                    value_159 = local_t2p_l2045_ad1b40c91f_30.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = local_t2p_l2045_ad1b40c91f_30.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    if value_161 is None:
                                                        raise PortableFault(1, None)
                                                    value_162 = value_161.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = (value_162._fields[6].get() if value_162._addressed & (1 << 6) else value_162._fields[6])
                                                    value_164 = value_163 - 2.0
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507(state, value_160, value_165)
                                            value_158()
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
                                    value_167 = None
                                    try:
                                        value_169 = local_t2p_l2045_ad1b40c91f_30.get()
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169.get()
                                        value_171 = (value_170._fields[5].get() if value_170._addressed & (1 << 5) else value_170._fields[5])
                                        if value_171 is None:
                                            raise PortableFault(1, None)
                                        value_172 = value_171.get()
                                        value_168 = value_172
                                    except PortableFault as value_173:
                                        value_167 = value_173
                                        value_168 = None
                                    value_174 = local_t2p_l2045_ad1b40c91f_30.get()
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    value_176 = (value_175._fields[6].get() if value_175._addressed & (1 << 6) else value_175._fields[6])
                                    value_177 = value_176 - 1.0
                                    value_178 = value_177
                                    if math.isnan(value_178):
                                        value_178 = 0
                                    elif math.isinf(value_178):
                                        value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                    else:
                                        value_178 = int(value_178)
                                    value_179 = int(value_178) & ((1 << 64) - 1)
                                    value_180 = local_t2p_l2054_6957ba8b43_137
                                    if value_167 is not None:
                                        raise value_167
                                    if value_179 < 0 or value_179 >= len(value_168.cells):
                                        raise PortableFault(1, None)
                                    value_168.cells[value_179].value = value_180
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_181 = local_t2p_l2045_ad1b40c91f_30.get()
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l2048_d7dbde51e2_51
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l2050_4153e5699b_66
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_sortPushRun_225733____cebc9e4c10(state, value_182, value_184, value_186)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_188 = local_t2p_l2048_d7dbde51e2_51
                            value_189 = local_t2p_l2050_4153e5699b_66
                            value_190 = value_188 + value_189
                            local_t2p_l2048_d7dbde51e2_51 = value_190
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_191 = local_t2p_l2049_64bdd6372b_53
                            value_192 = local_t2p_l2050_4153e5699b_66
                            value_193 = value_191 - value_192
                            local_t2p_l2049_64bdd6372b_53 = value_193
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
                while True:
                    try:
                        value_194 = local_t2p_l2045_ad1b40c91f_30.get()
                        if value_194 is None:
                            raise PortableFault(1, None)
                        value_195 = value_194.get()
                        value_196 = (value_195._fields[6].get() if value_195._addressed & (1 << 6) else value_195._fields[6])
                        value_197 = value_196 > 1.0
                        value_198 = value_197
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_198:
                        break
                    try:
                        try:
                            value_199 = local_t2p_l2045_ad1b40c91f_30.get()
                            if value_199 is None:
                                raise PortableFault(1, None)
                            value_200 = value_199.get()
                            value_201 = (value_200._fields[6].get() if value_200._addressed & (1 << 6) else value_200._fields[6])
                            value_202 = value_201 - 2.0
                            local_t2p_l2055_903339b70d_202 = value_202
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_204 = local_t2p_l2055_903339b70d_202
                            value_205 = value_204 > 0.0
                            value_206 = value_205
                            if value_205:
                                value_207 = local_t2p_l2045_ad1b40c91f_30.get()
                                _stmt_stack[-1].append(value_207)
                                if value_207 is None:
                                    raise PortableFault(1, None)
                                value_208 = value_207.get()
                                _stmt_stack[-1].append(value_208)
                                value_209 = (value_208._fields[4].get() if value_208._addressed & (1 << 4) else value_208._fields[4])
                                _stmt_stack[-1].append(value_209)
                                if value_209 is None:
                                    raise PortableFault(1, None)
                                value_210 = value_209.get()
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l2055_903339b70d_202
                                value_212 = value_211 - 1.0
                                value_213 = value_212
                                if math.isnan(value_213):
                                    value_213 = 0
                                elif math.isinf(value_213):
                                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                                else:
                                    value_213 = int(value_213)
                                value_214 = int(value_213) & ((1 << 64) - 1)
                                if value_214 < 0 or value_214 >= len(value_210.cells):
                                    raise PortableFault(1, None)
                                value_215 = value_210.cells[value_214].get()
                                value_216 = local_t2p_l2045_ad1b40c91f_30.get()
                                _stmt_stack[-1].append(value_216)
                                if value_216 is None:
                                    raise PortableFault(1, None)
                                value_217 = value_216.get()
                                _stmt_stack[-1].append(value_217)
                                value_218 = (value_217._fields[4].get() if value_217._addressed & (1 << 4) else value_217._fields[4])
                                _stmt_stack[-1].append(value_218)
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l2055_903339b70d_202
                                value_221 = value_220 + 1.0
                                value_222 = value_221
                                if math.isnan(value_222):
                                    value_222 = 0
                                elif math.isinf(value_222):
                                    value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                                else:
                                    value_222 = int(value_222)
                                value_223 = int(value_222) & ((1 << 64) - 1)
                                if value_223 < 0 or value_223 >= len(value_219.cells):
                                    raise PortableFault(1, None)
                                value_224 = value_219.cells[value_223].get()
                                value_225 = value_215 < value_224
                                value_206 = value_225
                            if value_206:
                                try:
                                    value_226 = local_t2p_l2055_903339b70d_202
                                    value_227 = value_226 - 1.0
                                    local_t2p_l2055_903339b70d_202 = value_227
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
                            value_228 = local_t2p_l2045_ad1b40c91f_30.get()
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = local_t2p_l2055_903339b70d_202
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507(state, value_229, value_231)
                        except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29 = False
def fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29(state, local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29"
    global _linked_fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29 = True
    with state._heap.frame(state, (local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1,)) as _roots:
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
                        value_5 = local_t2p_l2091_43a546c83e_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l2093_ff2a4a20bf_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2093_ff2a4a20bf_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2094_42c33c169c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2094_42c33c169c_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2094_42c33c169c_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87(state, value_17)
                local_t2p_l2095_3d3e3e9249_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2095_3d3e3e9249_18
                value_21 = value_20 > 4294967295.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = _Vector([], 0)
                        local_t2p_l2096_4af9f99203_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l2096_4af9f99203_28)
                    value_31 = value_30
                local_t2p_l2097_bcef4ff140_31 = value_31
                _roots.scopes[-1].append(local_t2p_l2097_bcef4ff140_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_33 = local_t2p_l2095_3d3e3e9249_18
                    value_34 = value_33 - 1.0
                    local_t2p_l2098_c450038df6_34 = value_34
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_36 = local_t2p_l2098_c450038df6_34
                            value_37 = value_36 >= 0.0
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l2097_bcef4ff140_31
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l2094_42c33c169c_14
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = local_t2p_l2098_c450038df6_34
                                        local_t2p_l2099_6c4d28240f_43 = value_43
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_45 = local_t2p_l2099_6c4d28240f_43
                                    value_46 = value_45 == 0.0
                                    if value_46:
                                        value_47 = "0"
                                    else:
                                        value_48 = local_t2p_l2099_6c4d28240f_43
                                        value_49 = _roots.keep(_t2p_float_text(value_48, 64, "Decimal"))
                                        value_47 = value_49
                                    value_50 = _roots.keep(value_47)
                                value_51 = "" + value_50
                                value_52 = value_51
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                _stmt_stack[-1].append(value_53)
                                state._heap.poll()
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = value_40.capacity
                                try:
                                    value_40.cells.append(_Cell(value_55))
                                    value_57 = len(value_40.cells)
                                    value_40.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                    if value_40.capacity != value_56:
                                        value_40.owner = object()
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
                                value_58 = local_t2p_l2098_c450038df6_34
                                value_59 = value_58 - 1.0
                                local_t2p_l2098_c450038df6_34 = value_59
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
                value_60 = local_t2p_l2097_bcef4ff140_31
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_61)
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

_linked_fn_t2p_rt_core_ts_internalDefine_240441____18800007b4 = False
def fn_t2p_rt_core_ts_internalDefine_240441____18800007b4(state, local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalDefine_240441____18800007b4"
    global _linked_fn_t2p_rt_core_ts_internalDefine_240441____18800007b4, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_internalDefine_240441____18800007b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_internalDefine_240441____18800007b4 = True
    with state._heap.frame(state, (local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_1ace6f09ebc9cd(value_10, _roots.operands[-1])
                value_12 = value_11 == 1
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2175_b072bcca05_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l2176_62e1e9d264_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2177_1529e6bfb8_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyDefine_254259____ce74479805(state, value_14, value_16, value_18)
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
                value_20 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_75f9ded744(state, value_21)
                value_23 = not (value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("t2p: Reflect descriptor writes on this exotic object need their native profile")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_24)
                        _stmt_stack[-1].append(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                state._heap.poll()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = local_t2p_l2175_b072bcca05_0.get()
                        value_29 = _Cell(value_28)
                        value_30 = local_t2p_l2176_62e1e9d264_1.get()
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_29, value_31], 2)
                        local_t2p_l2178_38b58ab1e0_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l2178_38b58ab1e0_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_27, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l2179_f924bfa8a1_37 = value_37
                _roots.scopes[-1].append(local_t2p_l2179_f924bfa8a1_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l2179_f924bfa8a1_37
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l2177_1529e6bfb8_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_44)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7(state, value_40, value_42, value_46)
                value_48 = not (value_47)
                if value_48:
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
                value_49 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2176_62e1e9d264_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2177_1529e6bfb8_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9(state, value_50, value_52, value_54)
                _stmt_stack[-1].append(value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace = False
def fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace(state, local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace"
    global _linked_fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_reflectDescriptor_244234__5b6dbc7ace = True
    with state._heap.frame(state, (local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2210_b4a30a906c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getOwnPropertyDescriptor called on non-object")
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
                value_11 = local_t2p_l2209_153e489c1a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2210_b4a30a906c_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_12, value_14)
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

_linked_fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91 = False
def fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91(state, local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1):
    "Generated function: fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91"
    global _linked_fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectExtensible_245281__cd6e833c91 = True
    with state._heap.frame(state, (local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2221_8df52da5c4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2222_483c1c1ad0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2222_483c1c1ad0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2222_483c1c1ad0_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.isExtensible called on non-object")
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
                value_13 = local_t2p_l2222_483c1c1ad0_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf = False
def fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf(state, local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1):
    "Generated function: fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf"
    global _linked_fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf, unit_73e301235121, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf = True
    with state._heap.frame(state, (local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2230_93866a0b9b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2231_9b2a490b24_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2232_404e9e3f0f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2232_404e9e3f0f_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2232_404e9e3f0f_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l2233_2bdeed0a57_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2233_2bdeed0a57_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2232_404e9e3f0f_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l2234_5f94661316_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2234_5f94661316_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2234_5f94661316_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2231_9b2a490b24_1.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = value_21.tag
                value_23 = value_22 != 0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2231_9b2a490b24_1.get()
                        value_25 = "t2p: Proxy " + value_24
                        value_26 = value_25 + " trap execution needs its native invariant profile"
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l2233_2bdeed0a57_11
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1 = False
def fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1(state, local_t2p_l2250_bc78649bad_0, local_t2p_l2251_949fac3eb5_1, local_t2p_l2252_a76c7c5586_2, local_t2p_l2253_3096a5c0b8_3, local_t2p_l2254_daef655804_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1"
    global _linked_fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1 = True
    with state._heap.frame(state, (local_t2p_l2250_bc78649bad_0, local_t2p_l2251_949fac3eb5_1, local_t2p_l2252_a76c7c5586_2, local_t2p_l2253_3096a5c0b8_3, local_t2p_l2254_daef655804_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2250_bc78649bad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("set")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2255_f5ea7e0899_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l2255_f5ea7e0899_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                local_t2p_l2256_ff1c995bc5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2256_ff1c995bc5_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2255_f5ea7e0899_9
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                local_t2p_l2257_6d9a03741a_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2257_6d9a03741a_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2257_6d9a03741a_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("set")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2258_4d645b49bd_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2258_4d645b49bd_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2258_4d645b49bd_22
                value_25 = value_24.tag
                value_26 = value_25 == 0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l2256_ff1c995bc5_13
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2251_949fac3eb5_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l2252_a76c7c5586_2.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l2253_3096a5c0b8_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l2254_daef655804_4.get()
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8(state, value_28, value_30, value_32, value_34, value_36)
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
                value_38 = local_t2p_l2258_4d645b49bd_22
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2257_6d9a03741a_17
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    try:
                        value_42 = local_t2p_l2256_ff1c995bc5_13
                        value_43 = _Cell(value_42)
                        value_44 = local_t2p_l2251_949fac3eb5_1.get()
                        value_45 = _Cell(value_44)
                        value_46 = local_t2p_l2252_a76c7c5586_2.get()
                        value_47 = _Cell(value_46)
                        value_48 = local_t2p_l2253_3096a5c0b8_3.get()
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_43, value_45, value_47, value_49], 4)
                        local_t2p_l2259_01420724b8_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l2259_01420724b8_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_39, value_41, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                value_58 = not (value_57)
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2254_daef655804_4.get()
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l2251_949fac3eb5_1.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_61)
                                value_63 = "'set' on proxy: trap returned falsish for property '" + value_62
                                value_64 = value_63 + "'"
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_65)
                                _stmt_stack[-1].append(value_66)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_67)
                state._heap.poll()
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        value_69 = local_t2p_l2256_ff1c995bc5_13
                        value_70 = _Cell(value_69)
                        value_71 = local_t2p_l2251_949fac3eb5_1.get()
                        value_72 = _Cell(value_71)
                        value_73 = _Vector([value_70, value_72], 2)
                        local_t2p_l2260_0b6b92a911_73 = _roots.bind(_Cell(value_73))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l2260_0b6b92a911_73)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_68, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l2261_060daab1a6_78 = value_78
                _roots.scopes[-1].append(local_t2p_l2261_060daab1a6_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l2261_060daab1a6_78
                value_81 = value_80.tag
                value_82 = value_81 != 0
                value_83 = value_82
                if value_82:
                    value_84 = local_t2p_l2261_060daab1a6_78
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell("configurable")
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                    value_90 = not (value_89)
                    value_83 = value_90
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l2261_060daab1a6_78
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("value")
                        _stmt_stack[-1].append(value_93)
                        value_94 = fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_92, value_93)
                        value_95 = value_94
                        if value_94:
                            value_96 = local_t2p_l2261_060daab1a6_78
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell("writable")
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                            value_102 = not (value_101)
                            value_95 = value_102
                        value_103 = value_95
                        if value_95:
                            value_104 = local_t2p_l2252_a76c7c5586_2.get()
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l2261_060daab1a6_78
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("value")
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_105, value_110)
                            value_112 = not (value_111)
                            value_103 = value_112
                        if value_103:
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l2251_949fac3eb5_1.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_114)
                                value_116 = "'set' on proxy: trap returned truish for property '" + value_115
                                value_117 = value_116 + "' which exists in the proxy target as a non-configurable and non-writable data property with a different value"
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_118)
                                _stmt_stack[-1].append(value_119)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = local_t2p_l2261_060daab1a6_78
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("set")
                        _stmt_stack[-1].append(value_122)
                        value_123 = fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_121, value_122)
                        value_124 = value_123
                        if value_123:
                            value_125 = local_t2p_l2261_060daab1a6_78
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell("set")
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = value_128.tag
                            value_130 = value_129 == 0
                            value_124 = value_130
                        if value_124:
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l2251_949fac3eb5_1.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_132)
                                value_134 = "'set' on proxy: trap returned truish for property '" + value_133
                                value_135 = value_134 + "' which exists in the proxy target as a non-configurable and non-writable accessor property without a setter"
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_136)
                                _stmt_stack[-1].append(value_137)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8 = False
def fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8(state, local_t2p_l2262_1bffba8a5f_0, local_t2p_l2263_2b24e2487d_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8"
    global _linked_fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8 = True
    with state._heap.frame(state, (local_t2p_l2262_1bffba8a5f_0, local_t2p_l2263_2b24e2487d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2262_1bffba8a5f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("has")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2264_adfcef743e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2264_adfcef743e_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2264_adfcef743e_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l2265_6a80d3f0f1_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2265_6a80d3f0f1_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2264_adfcef743e_6
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                local_t2p_l2266_ea174b0837_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2266_ea174b0837_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2266_ea174b0837_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("has")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2267_4ea27f0f15_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2267_4ea27f0f15_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2267_4ea27f0f15_19
                value_22 = value_21.tag
                value_23 = value_22 == 0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2265_6a80d3f0f1_10
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2263_2b24e2487d_1.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_25, value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2267_4ea27f0f15_19
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2266_ea174b0837_14
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l2265_6a80d3f0f1_10
                        value_34 = _Cell(value_33)
                        value_35 = local_t2p_l2263_2b24e2487d_1.get()
                        value_36 = _Cell(value_35)
                        value_37 = _Vector([value_34, value_36], 2)
                        local_t2p_l2268_b089d2ef09_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l2268_b089d2ef09_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_30, value_32, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l2265_6a80d3f0f1_10
                        value_48 = _Cell(value_47)
                        value_49 = local_t2p_l2263_2b24e2487d_1.get()
                        value_50 = _Cell(value_49)
                        value_51 = _Vector([value_48, value_50], 2)
                        local_t2p_l2269_a01c996eda_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l2269_a01c996eda_51)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_46, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l2270_5d98dda04f_56 = value_56
                _roots.scopes[-1].append(local_t2p_l2270_5d98dda04f_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2270_5d98dda04f_56
                value_59 = value_58.tag
                value_60 = value_59 != 0
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l2270_5d98dda04f_56
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("configurable")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                        value_67 = not (value_66)
                        if value_67:
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l2263_2b24e2487d_1.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_69)
                                value_71 = "'has' on proxy: trap returned falsish for property '" + value_70
                                value_72 = value_71 + "' which exists in the proxy target as non-configurable"
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_73)
                                _stmt_stack[-1].append(value_74)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = local_t2p_l2265_6a80d3f0f1_10
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_76)
                        value_78 = not (value_77)
                        if value_78:
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l2263_2b24e2487d_1.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_80)
                                value_82 = "'has' on proxy: trap returned falsish for property '" + value_81
                                value_83 = value_82 + "' but the proxy target is not extensible"
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_84)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84 = False
def fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84(state, local_t2p_l2377_fdca215500_0, local_t2p_l2378_e598130898_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84"
    global _linked_fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxySetPrototype_260325__9ef6bd9e84 = True
    with state._heap.frame(state, (local_t2p_l2377_fdca215500_0, local_t2p_l2378_e598130898_1,)) as _roots:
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
                        value_5 = local_t2p_l2377_fdca215500_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("setPrototypeOf")
                        _stmt_stack[-1].append(value_7)
                        value_8 = fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l2378_e598130898_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_9, value_11], 2))
                        local_t2p_l2379_235b47e7fe_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l2379_235b47e7fe_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_327_12a0bd9f16(state, value_4, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271610____c8587af465 = False
def fn_t2p_rt_core_ts_t2p_top_271610____c8587af465(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271610____c8587af465"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271610____c8587af465, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271610____c8587af465:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271610____c8587af465 = True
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
                value_3 = _Cell("every")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38 = False
def fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38 = True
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
                value_3 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273006____316673b71d = False
def fn_t2p_rt_core_ts_t2p_top_273006____316673b71d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273006____316673b71d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273006____316673b71d, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273006____316673b71d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273006____316673b71d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("slice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8 = False
def fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("padEnd")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55), (state, ))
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

_linked_fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d = False
def fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d(state, local_t2p_l2541_83c3150047_0, local_t2p_l2542_315eb7567c_1):
    "Generated function: fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d"
    global _linked_fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d, unit_232313f05355, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefConstruct_292615___e53780bd2d = True
    with state._heap.frame(state, (local_t2p_l2541_83c3150047_0, local_t2p_l2542_315eb7567c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2542_315eb7567c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2543_a58e259603_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2543_a58e259603_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2543_a58e259603_6
                value_9 = value_8.tag
                value_10 = value_9 == 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l2543_a58e259603_6
                    value_13 = value_12.tag
                    value_14 = value_13 == 6
                    value_15 = value_14
                    if value_14:
                        value_16 = local_t2p_l2543_a58e259603_6
                        if value_16.tag != 6:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9(state, value_18)
                        value_15 = value_19
                    value_11 = value_15
                local_t2p_l2544_88d7b321d3_19 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2544_88d7b321d3_19
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("WeakRef: invalid target")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2541_83c3150047_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.tag
                value_27 = value_26 == 7
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2541_83c3150047_0.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 7:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l2543_a58e259603_6
                        if not isinstance(value_28, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
                        value_28.set_entry(value_30, value_31)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a = False
def fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, local_t2p_l2638_aeecc47dc1_0, local_t2p_l2639_5ac30c922b_1):
    "Generated function: fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a"
    global _linked_fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a = True
    with state._heap.frame(state, (local_t2p_l2638_aeecc47dc1_0, local_t2p_l2639_5ac30c922b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2638_aeecc47dc1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2638_aeecc47dc1_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                            local_t2p_l2640_114ba95d4a_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2640_114ba95d4a_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2640_114ba95d4a_10
                            value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                            value_14 = value_13 == 18
                            if value_14:
                                try:
                                    value_15 = local_t2p_l2640_114ba95d4a_10
                                    if value_15.tag != 18:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[0].get()
                                    _roots.operands[0].append(value_16)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2639_5ac30c922b_1.get()
                value_18 = value_17 + " called on incompatible receiver"
                value_19 = "Method Set.prototype." + value_18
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
            _stmt_stack.append([])
            try:
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newEntries_302190____71cb642750(state)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec = False
def fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec(state, local_t2p_l2650_281953fed8_0, local_t2p_l2651_f2b469e316_1, local_t2p_l2652_4b7793be90_2):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec, unit_232313f05355, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_b36aa169ec = True
    with state._heap.frame(state, (local_t2p_l2650_281953fed8_0, local_t2p_l2651_f2b469e316_1, local_t2p_l2652_4b7793be90_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newEntries_302190____71cb642750(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l2653_ba879553c1_4 = _roots.bind(_Cell(value_4))
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l2650_281953fed8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l2650_281953fed8_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                    value_15 = value_14 == 17
                    value_9 = value_15
                if value_9:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l2650_281953fed8_0.get()
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                            if value_19.tag != 17:
                                raise PortableFault(1, None)
                            value_20 = value_19.cells[0].get()
                            local_t2p_l2654_20bcddf4ad_20 = _roots.bind(_Cell(value_20))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2655_b827e3bef0_21 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_23 = local_t2p_l2655_b827e3bef0_21
                                        value_24 = local_t2p_l2654_20bcddf4ad_20.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = len(value_27.cells)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        value_30 = float(value_29)
                                        value_31 = value_23 < value_30
                                        value_32 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_32:
                                        break
                                    try:
                                        def value_33():
                                            nonlocal local_t2p_l2655_b827e3bef0_21
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l2654_20bcddf4ad_20.get()
                                                _stmt_stack[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l2655_b827e3bef0_21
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
                                                if value_41:
                                                    with _roots.heap.statement_context:
                                                        value_42 = local_t2p_l2653_ba879553c1_4.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l2654_20bcddf4ad_20.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        if value_44 is None:
                                                            raise PortableFault(1, None)
                                                        value_45 = value_44.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                                        _stmt_stack[-1].append(value_46)
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = local_t2p_l2655_b827e3bef0_21
                                                        value_49 = value_48
                                                        if math.isnan(value_49):
                                                            value_49 = 0
                                                        elif math.isinf(value_49):
                                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                                        else:
                                                            value_49 = int(value_49)
                                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                                            raise PortableFault(1, None)
                                                        value_51 = value_47.cells[value_50].get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l2654_20bcddf4ad_20.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                                        _stmt_stack[-1].append(value_55)
                                                        if value_55 is None:
                                                            raise PortableFault(1, None)
                                                        value_56 = value_55.get()
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = local_t2p_l2655_b827e3bef0_21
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
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb(state, value_43, value_52, value_61)
                                                else:
                                                    pass
                                        value_33()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_63():
                                            nonlocal local_t2p_l2655_b827e3bef0_21
                                            try:
                                                value_64 = local_t2p_l2655_b827e3bef0_21
                                                value_65 = value_64 + 1.0
                                                local_t2p_l2655_b827e3bef0_21 = value_65
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l2650_281953fed8_0.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = value_66.tag
                        value_68 = value_67 != 0
                        if value_68:
                            _stmt_stack.append([])
                            try:
                                value_69 = _Cell("t2p: an async context frame needs its original Map parent")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_69)
                                _stmt_stack[-1].append(value_70)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l2653_ba879553c1_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l2651_f2b469e316_1.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l2652_4b7793be90_2.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb(state, value_72, value_74, value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l2653_ba879553c1_4.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(17, [value_81])
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_79, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = value_84
                _stmt_stack[-1].append(value_85)
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_85,))
                _stmt_stack[-1].append(value_86)
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b = False
def fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b(state, local_t2p_l2663_5073f6205c_0, local_t2p_l2664_55074d5486_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b, unit_7b3fe7ddb961, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_078f60f49b = True
    with state._heap.frame(state, (local_t2p_l2663_5073f6205c_0, local_t2p_l2664_55074d5486_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2663_5073f6205c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2663_5073f6205c_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_frameEntries_304889____755e1b200c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l2664_55074d5486_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a(state, value_9, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_mapClear_306854____f41daace76 = False
def fn_t2p_rt_core_ts_mapClear_306854____f41daace76(state, local_t2p_l2681_1849d71306_0, local_t2p_l2682_caff49f910_1):
    "Generated function: fn_t2p_rt_core_ts_mapClear_306854____f41daace76"
    global _linked_fn_t2p_rt_core_ts_mapClear_306854____f41daace76, unit_232313f05355, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClear_306854____f41daace76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClear_306854____f41daace76 = True
    with state._heap.frame(state, (local_t2p_l2681_1849d71306_0, local_t2p_l2682_caff49f910_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2681_1849d71306_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("clear")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93(state, value_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2 = False
def fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, local_t2p_l2830_06e9b8a91d_0, local_t2p_l2831_ff698e289d_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2 = True
    with state._heap.frame(state, (local_t2p_l2830_06e9b8a91d_0, local_t2p_l2831_ff698e289d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2830_06e9b8a91d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2831_ff698e289d_1.get()
                value_6 = value_5
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d(state, value_4, value_8)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0 = False
def fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0(state, local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0"
    global _linked_fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0 = True
    with state._heap.frame(state, (local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2935_618f3a027c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2935_618f3a027c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2935_618f3a027c_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Object.defineProperty called on non-object")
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
                value_13 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2936_ce54a83376_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2936_ce54a83376_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2935_618f3a027c_6
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2936_ce54a83376_18
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9(state, value_21, value_23, value_30)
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

_linked_fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477 = False
def fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477(state, local_t2p_l3012_3c7a8a014d_0, local_t2p_l3013_f9a436be0f_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477"
    global _linked_fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477 = True
    with state._heap.frame(state, (local_t2p_l3012_3c7a8a014d_0, local_t2p_l3013_f9a436be0f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3013_f9a436be0f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab(state, value_7, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f = False
def fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f(state, local_t2p_l3122_b8f189c34b_0, local_t2p_l3123_8779e9e419_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f"
    global _linked_fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFrom_356558____993dd22b1f = True
    with state._heap.frame(state, (local_t2p_l3122_b8f189c34b_0, local_t2p_l3123_8779e9e419_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3123_8779e9e419_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3124_e78ff10980_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3124_e78ff10980_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3123_8779e9e419_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3125_a94cffe735_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3125_a94cffe735_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3125_a94cffe735_11
                value_14 = value_13.tag
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3125_a94cffe735_11
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l3124_e78ff10980_6
                value_20 = value_19.tag
                value_21 = value_20 == 0
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l3124_e78ff10980_6
                    value_24 = value_23.tag
                    value_25 = value_24 == 1
                    value_22 = value_25
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l3124_e78ff10980_6
                        value_27 = value_26.tag
                        value_28 = value_27 == 1
                        if value_28:
                            value_29 = "object null"
                        else:
                            value_29 = "undefined"
                        value_30 = value_29 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_31 = "" + value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        raise _Return(value_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l3124_e78ff10980_6
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("iterator")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l3126_7f01332f94_39 = value_39
                _roots.scopes[-1].append(local_t2p_l3126_7f01332f94_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l3126_7f01332f94_39
                value_42 = value_41.tag
                value_43 = value_42 == 0
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l3126_7f01332f94_39
                    value_46 = value_45.tag
                    value_47 = value_46 == 1
                    value_44 = value_47
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l3124_e78ff10980_6
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l3125_a94cffe735_11
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l3123_8779e9e419_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(2.0)
                        _stmt_stack[-1].append(value_54)
                        value_55 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_arrayFromLike_358037____8264c44f47(state, value_49, value_51, value_56)
                        _stmt_stack[-1].append(value_57)
                        raise _Return(value_57)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l3126_7f01332f94_39
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_59)
                value_61 = not (value_60)
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("%Array%.from requires that the property of the first argument, items[Symbol.iterator], when exists, be a function")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        raise _Return(value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l3124_e78ff10980_6
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3126_7f01332f94_39
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7(state, value_65, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l3127_07d2b2bf3b_68 = _roots.bind(_Cell(value_68))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_70 = _Vector([], 0)
                        local_t2p_l3128_288a314170_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l3128_288a314170_70)
                    value_73 = value_72
                local_t2p_l3129_0def057774_73 = value_73
                _roots.scopes[-1].append(local_t2p_l3129_0def057774_73)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3130_8f4c83a7d4_74 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_76 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l3127_07d2b2bf3b_68.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(0.0)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_79, value_80)
                            local_t2p_l3131_e1b3bfe0e1_81 = value_81
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_83 = local_t2p_l3131_e1b3bfe0e1_81
                                    value_84 = value_83 >= 0.0
                                    value_85 = value_84
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_85:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l3127_07d2b2bf3b_68.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = local_t2p_l3131_e1b3bfe0e1_81
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_87, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            local_t2p_l3132_f69f176201_90 = _roots.bind(_Cell(value_90))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_92 = local_t2p_l3129_0def057774_73
                                            if value_92 is None:
                                                raise PortableFault(1, None)
                                            value_93 = value_92.get()
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = local_t2p_l3125_a94cffe735_11
                                            value_95 = value_94.tag
                                            value_96 = value_95 == 0
                                            if value_96:
                                                value_98 = local_t2p_l3132_f69f176201_90.get()
                                                _stmt_stack[-1].append(value_98)
                                                value_97 = value_98
                                            else:
                                                value_99 = local_t2p_l3125_a94cffe735_11
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l3123_8779e9e419_1.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell(2.0)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_102, value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                def value_106():
                                                    nonlocal local_t2p_l3130_8f4c83a7d4_74, local_t2p_l3131_e1b3bfe0e1_81
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_107 = local_t2p_l3132_f69f176201_90.get()
                                                            value_108 = _Cell(value_107)
                                                            value_109 = local_t2p_l3130_8f4c83a7d4_74
                                                            value_110 = value_109
                                                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
                                                            value_112 = _Cell(value_111)
                                                            value_113 = _Vector([value_108, value_112], 2)
                                                            local_t2p_l3133_a75fd1c092_113 = _roots.bind(_Cell(value_113))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_115 = _roots.keep(local_t2p_l3133_a75fd1c092_113)
                                                        value_116 = value_115
                                                    return value_116
                                                value_117 = _roots.keep(value_106())
                                                value_118 = _Cell(value_117)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_100, value_105, value_118)
                                                _stmt_stack[-1].append(value_119)
                                                value_97 = value_119
                                            value_120 = value_93.capacity
                                            try:
                                                value_93.cells.append(_Cell(value_97))
                                                value_121 = len(value_93.cells)
                                                value_93.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                                if value_93.capacity != value_120:
                                                    value_93.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        try:
                                            value_122 = local_t2p_l3130_8f4c83a7d4_74
                                            value_123 = value_122 + 1.0
                                            local_t2p_l3130_8f4c83a7d4_74 = value_123
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_124 = local_t2p_l3127_07d2b2bf3b_68.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = local_t2p_l3131_e1b3bfe0e1_81
                                            value_127 = value_126 + 1.0
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_125, value_128)
                                            local_t2p_l3131_e1b3bfe0e1_81 = value_129
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_77:
                        if value_77.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l3134_42be3cc762_129 = _roots.bind(_Cell(value_77.value))
                                _stmt_stack.append([])
                                try:
                                    value_131 = None
                                    try:
                                        try:
                                            def value_133():
                                                nonlocal local_t2p_l3130_8f4c83a7d4_74
                                                _stmt_stack.append([])
                                                try:
                                                    value_134 = local_t2p_l3127_07d2b2bf3b_68.get()
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = _Cell(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_135)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_133()
                                        except _Thrown as value_132:
                                            if value_132.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3135_f26e03e406_136 = _roots.bind(_Cell(value_132.value))
                                            else:
                                                raise
                                    except BaseException as value_132:
                                        value_131 = value_132
                                    if not isinstance(value_131, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_131):
                                                pass
                                        except BaseException as value_132:
                                            value_131 = value_132
                                    if value_131 is not None:
                                        raise value_131
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l3134_42be3cc762_129.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_139)
                                    _stmt_stack[-1].append(value_140)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_77:
                    value_76 = value_77
                if not isinstance(value_76, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_76):
                            pass
                    except BaseException as value_77:
                        value_76 = value_77
                if value_76 is not None:
                    raise value_76
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l3129_0def057774_73
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_142)
                _stmt_stack[-1].append(value_143)
                raise _Return(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94 = False
def fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94(state, local_t2p_l3203_dc7cdf746b_0, local_t2p_l3204_6d3c2657b4_1, local_t2p_l3205_57510d8be1_2):
    "Generated function: fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94"
    global _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94 = True
    with state._heap.frame(state, (local_t2p_l3203_dc7cdf746b_0, local_t2p_l3204_6d3c2657b4_1, local_t2p_l3205_57510d8be1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3203_dc7cdf746b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    try:
                        value_7 = local_t2p_l3203_dc7cdf746b_0.get()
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
                value_8 = local_t2p_l3203_dc7cdf746b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3204_6d3c2657b4_1.get()
                if value_10:
                    value_11 = "toString"
                else:
                    value_11 = "valueOf"
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3206_86e2320245_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3206_86e2320245_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3206_86e2320245_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_16)
                if value_17:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3206_86e2320245_13
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l3203_dc7cdf746b_0.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = _Vector([], 0)
                                    local_t2p_l3207_a50bf9ca46_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_24 = _roots.keep(local_t2p_l3207_a50bf9ca46_22)
                                value_25 = value_24
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_19, value_21, value_26)
                            _stmt_stack[-1].append(value_27)
                            local_t2p_l3208_8c1ef64650_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l3208_8c1ef64650_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l3208_8c1ef64650_27
                            value_30 = value_29.tag
                            value_31 = value_30 != 7
                            if value_31:
                                try:
                                    value_32 = local_t2p_l3208_8c1ef64650_27
                                    _roots.operands[0].append(value_32)
                                    return value_32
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
                value_33 = local_t2p_l3203_dc7cdf746b_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3204_6d3c2657b4_1.get()
                if value_35:
                    value_36 = "valueOf"
                else:
                    value_36 = "toString"
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l3209_b4a043f9b4_38 = value_38
                _roots.scopes[-1].append(local_t2p_l3209_b4a043f9b4_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l3209_b4a043f9b4_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_41)
                if value_42:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l3209_b4a043f9b4_38
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l3203_dc7cdf746b_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                try:
                                    value_47 = _Vector([], 0)
                                    local_t2p_l3210_afda40da82_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l3210_afda40da82_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_44, value_46, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l3211_90eb69b7e1_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l3211_90eb69b7e1_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l3211_90eb69b7e1_52
                            value_55 = value_54.tag
                            value_56 = value_55 != 7
                            if value_56:
                                try:
                                    value_57 = local_t2p_l3211_90eb69b7e1_52
                                    _roots.operands[0].append(value_57)
                                    return value_57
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
                value_58 = local_t2p_l3205_57510d8be1_2.get()
                value_59 = value_58 + "Cannot convert object to primitive value"
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8 = False
def fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8(state, local_t2p_l3294_5eb8c8f3f4_0, local_t2p_l3295_3bf6f7cfa3_1):
    "Generated function: fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8"
    global _linked_fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathImul_377053____2f88ad4bc8 = True
    with state._heap.frame(state, (local_t2p_l3294_5eb8c8f3f4_0, local_t2p_l3295_3bf6f7cfa3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3295_3bf6f7cfa3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_7)
                local_t2p_l3296_79c1228758_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3295_3bf6f7cfa3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_14)
                local_t2p_l3297_4ae10a3053_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l3297_4ae10a3053_15
                if 65536.0 == 0.0:
                    value_18 = float('nan')
                else:
                    try:
                        value_18 = math.fmod(value_17, 65536.0)
                    except ValueError:
                        value_18 = float('nan')
                local_t2p_l3298_24bdbc7fc2_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l3296_79c1228758_8
                if 65536.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 65536.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = local_t2p_l3297_4ae10a3053_15
                value_23 = local_t2p_l3298_24bdbc7fc2_18
                value_24 = value_22 - value_23
                if 65536.0 == 0.0:
                    value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 65536.0))
                else:
                    value_25 = value_24 / 65536.0
                value_26 = value_21 * value_25
                if 65536.0 == 0.0:
                    value_27 = float('nan')
                else:
                    try:
                        value_27 = math.fmod(value_26, 65536.0)
                    except ValueError:
                        value_27 = float('nan')
                value_28 = value_27 * 65536.0
                value_29 = local_t2p_l3296_79c1228758_8
                value_30 = local_t2p_l3298_24bdbc7fc2_18
                value_31 = value_29 * value_30
                value_32 = value_28 + value_31
                if 4294967296.0 == 0.0:
                    value_33 = float('nan')
                else:
                    try:
                        value_33 = math.fmod(value_32, 4294967296.0)
                    except ValueError:
                        value_33 = float('nan')
                local_t2p_l3299_adbb96c145_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l3299_adbb96c145_33
                value_36 = value_35 >= 2147483648.0
                if value_36:
                    value_38 = local_t2p_l3299_adbb96c145_33
                    value_39 = value_38 - 4294967296.0
                    value_37 = value_39
                else:
                    value_40 = local_t2p_l3299_adbb96c145_33
                    value_37 = value_40
                value_41 = value_37
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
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

def fn_t2p_rt_core_ts_positiveRoot_380261____1abefdc3c1(state, local_t2p_l3347_982862c29c_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_positiveRoot_380261____1abefdc3c1"
    with state._heap.frame(state, (local_t2p_l3347_982862c29c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l3347_982862c29c_0.get()
                local_t2p_l3348_9c6f42f660_2 = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3349_21a39c7a33_3 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l3348_9c6f42f660_2
                        value_6 = value_5 >= 4.0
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
                            value_8 = local_t2p_l3348_9c6f42f660_2
                            if 4.0 == 0.0:
                                value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 4.0))
                            else:
                                value_9 = value_8 / 4.0
                            local_t2p_l3348_9c6f42f660_2 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_10 = local_t2p_l3349_21a39c7a33_3
                            value_11 = value_10 * 2.0
                            local_t2p_l3349_21a39c7a33_3 = value_11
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
                        value_12 = local_t2p_l3348_9c6f42f660_2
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
                            value_15 = local_t2p_l3348_9c6f42f660_2
                            value_16 = value_15 * 4.0
                            local_t2p_l3348_9c6f42f660_2 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_17 = local_t2p_l3349_21a39c7a33_3
                            if 2.0 == 0.0:
                                value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                            else:
                                value_18 = value_17 / 2.0
                            local_t2p_l3349_21a39c7a33_3 = value_18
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
                local_t2p_l3350_cb4a3d49c2_18 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3351_37a63b0dd7_19 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l3348_9c6f42f660_2
                value_22 = value_21 - 1.0
                local_t2p_l3352_6ac09cb387_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3353_2216a74225_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l3353_2216a74225_23
                            value_26 = value_25 < 52.0
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l3351_37a63b0dd7_19
                                if 2.0 == 0.0:
                                    value_29 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, 2.0))
                                else:
                                    value_29 = value_28 / 2.0
                                local_t2p_l3351_37a63b0dd7_19 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_30 = local_t2p_l3352_6ac09cb387_22
                                value_31 = value_30 * 2.0
                                local_t2p_l3352_6ac09cb387_22 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_32 = local_t2p_l3352_6ac09cb387_22
                                value_33 = local_t2p_l3350_cb4a3d49c2_18
                                value_34 = 2.0 * value_33
                                value_35 = value_32 - value_34
                                local_t2p_l3354_ea9d3c9293_35 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l3354_ea9d3c9293_35
                                value_38 = local_t2p_l3351_37a63b0dd7_19
                                value_39 = value_37 >= value_38
                                if value_39:
                                    try:
                                        value_40 = local_t2p_l3354_ea9d3c9293_35
                                        value_41 = local_t2p_l3351_37a63b0dd7_19
                                        value_42 = value_40 - value_41
                                        local_t2p_l3352_6ac09cb387_22 = value_42
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_43 = local_t2p_l3350_cb4a3d49c2_18
                                        value_44 = local_t2p_l3351_37a63b0dd7_19
                                        value_45 = value_43 + value_44
                                        local_t2p_l3350_cb4a3d49c2_18 = value_45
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
                                value_46 = local_t2p_l3353_2216a74225_23
                                value_47 = value_46 + 1.0
                                local_t2p_l3353_2216a74225_23 = value_47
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
                value_48 = local_t2p_l3352_6ac09cb387_22
                value_49 = local_t2p_l3350_cb4a3d49c2_18
                value_50 = value_48 > value_49
                if value_50:
                    value_52 = local_t2p_l3350_cb4a3d49c2_18
                    value_53 = local_t2p_l3351_37a63b0dd7_19
                    value_54 = value_52 + value_53
                    value_51 = value_54
                else:
                    value_55 = local_t2p_l3350_cb4a3d49c2_18
                    value_51 = value_55
                value_56 = local_t2p_l3349_21a39c7a33_3
                value_57 = value_51 * value_56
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

_linked_fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852 = False
def fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852(state, local_t2p_l3368_dc984f49db_0, local_t2p_l3369_acfb73e2cc_1):
    "Generated function: fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852"
    global _linked_fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mathSqrt_382124____a091aca852 = True
    with state._heap.frame(state, (local_t2p_l3368_dc984f49db_0, local_t2p_l3369_acfb73e2cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3369_acfb73e2cc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_7)
                local_t2p_l3370_96cb4c03b2_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3370_96cb4c03b2_8
                value_11 = value_10 < 0.0
                if value_11:
                    if 0.0 == 0.0:
                        value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_13 = 0.0 / 0.0
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l3370_96cb4c03b2_8
                    value_15 = value_14 == 0.0
                    if value_15:
                        value_17 = local_t2p_l3370_96cb4c03b2_8
                        value_16 = value_17
                    else:
                        value_18 = local_t2p_l3370_96cb4c03b2_8
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(0.5)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_power_382289____5def2a0508(state, value_19, value_20)
                        value_16 = value_21
                    value_12 = value_16
                value_22 = value_12
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                _stmt_stack[-1].append(value_23)
                state._heap.poll()
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a = False
def fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a(state, local_t2p_l3389_fb5bc52b41_0, local_t2p_l3390_22cc3b2b6c_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a"
    global _linked_fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a = True
    with state._heap.frame(state, (local_t2p_l3389_fb5bc52b41_0, local_t2p_l3390_22cc3b2b6c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3390_22cc3b2b6c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3391_4244a32e07_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3391_4244a32e07_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3391_4244a32e07_6
                value_9 = value_8.tag
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3391_4244a32e07_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l3391_4244a32e07_6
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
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

_linked_fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba = False
def fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba(state, local_t2p_l3402_2ace61ff1a_0, local_t2p_l3403_788eb3bf76_1):
    "Generated function: fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba"
    global _linked_fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba, unit_232313f05355, unit_3d0c4d3b503e, unit_524762336638, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_numberToFixed_386710____f9c34ff0ba = True
    with state._heap.frame(state, (local_t2p_l3402_2ace61ff1a_0, local_t2p_l3403_788eb3bf76_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3402_2ace61ff1a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toFixed")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611(state, value_4, value_5)
                local_t2p_l3404_2dad1aeb62_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3403_788eb3bf76_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_12)
                local_t2p_l3405_f997643c6c_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3405_f997643c6c_13
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l3405_f997643c6c_13
                    value_19 = value_18 > 100.0
                    value_17 = value_19
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("toFixed() digits argument must be between 0 and 100")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_24)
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
                value_26 = local_t2p_l3404_2dad1aeb62_6
                value_27 = value_26 < 0.0
                if value_27:
                    value_29 = local_t2p_l3404_2dad1aeb62_6
                    value_30 = -(value_29)
                    value_28 = value_30
                else:
                    value_31 = local_t2p_l3404_2dad1aeb62_6
                    value_28 = value_31
                local_t2p_l3406_c12c44ca88_31 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l3406_c12c44ca88_31
                value_34 = local_t2p_l3406_c12c44ca88_31
                value_35 = value_33 != value_34
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l3406_c12c44ca88_31
                    value_38 = value_37 >= 1e21
                    value_36 = value_38
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l3404_2dad1aeb62_6
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        state._heap.poll()
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_42)
                        value_44 = value_43
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        state._heap.poll()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l3405_f997643c6c_13
                local_t2p_l3407_f5d51500ec_46 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_48 = local_t2p_l3406_c12c44ca88_31
                        value_49 = value_48 >= 9007199254740992.0
                        value_50 = value_49
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_50:
                        break
                    try:
                        try:
                            value_51 = local_t2p_l3406_c12c44ca88_31
                            if 2.0 == 0.0:
                                value_52 = float('nan') if value_51 == 0.0 or math.isnan(value_51) else math.copysign(float('inf'), value_51 * math.copysign(1.0, 2.0))
                            else:
                                value_52 = value_51 / 2.0
                            local_t2p_l3406_c12c44ca88_31 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_53 = local_t2p_l3407_f5d51500ec_46
                            value_54 = value_53 + 1.0
                            local_t2p_l3407_f5d51500ec_46 = value_54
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
                        value_55 = local_t2p_l3406_c12c44ca88_31
                        if 1.0 == 0.0:
                            value_56 = float('nan')
                        else:
                            try:
                                value_56 = math.fmod(value_55, 1.0)
                            except ValueError:
                                value_56 = float('nan')
                        value_57 = value_56 != 0.0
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
                            value_59 = local_t2p_l3406_c12c44ca88_31
                            value_60 = value_59 * 2.0
                            local_t2p_l3406_c12c44ca88_31 = value_60
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_61 = local_t2p_l3407_f5d51500ec_46
                            value_62 = value_61 - 1.0
                            local_t2p_l3407_f5d51500ec_46 = value_62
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
                value_63 = local_t2p_l3406_c12c44ca88_31
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l3408_40c663f92a_65 = _roots.bind(_Cell(value_65))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3409_a6a836600f_66 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_68 = local_t2p_l3409_a6a836600f_66
                            value_69 = local_t2p_l3405_f997643c6c_13
                            value_70 = value_68 < value_69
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
                                value_72 = local_t2p_l3408_40c663f92a_65.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(5.0)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(0.0)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_73, value_74, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l3408_40c663f92a_65.value = value_76
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_77 = local_t2p_l3409_a6a836600f_66
                                value_78 = value_77 + 1.0
                                local_t2p_l3409_a6a836600f_66 = value_78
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
                value_79 = local_t2p_l3407_f5d51500ec_46
                value_80 = value_79 < 0.0
                if value_80:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_81 = _Cell(1.0)
                                    value_82 = _Vector([value_81], 1)
                                    local_t2p_l3410_43978669da_82 = _roots.bind(_Cell(value_82))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_84 = _roots.keep(local_t2p_l3410_43978669da_82)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l3407_f5d51500ec_46
                            value_88 = -(value_87)
                            value_89 = value_88 - 1.0
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_86, value_90)
                            _stmt_stack[-1].append(value_91)
                            local_t2p_l3411_f8a4dfd30d_91 = value_91
                            _roots.scopes[-1].append(local_t2p_l3411_f8a4dfd30d_91)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_93 = local_t2p_l3408_40c663f92a_65.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l3411_f8a4dfd30d_91
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_94, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l3407_f5d51500ec_46
                            value_100 = -(value_99)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_98, value_101)
                            _stmt_stack[-1].append(value_102)
                            local_t2p_l3408_40c663f92a_65.value = value_102
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = local_t2p_l3408_40c663f92a_65.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l3407_f5d51500ec_46
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_104, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l3408_40c663f92a_65.value = value_107
                    except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l3408_40c663f92a_65.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(10.0)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_109, value_110)
                _stmt_stack[-1].append(value_111)
                local_t2p_l3412_b398baef69_111 = value_111
                _roots.scopes[-1].append(local_t2p_l3412_b398baef69_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l3404_2dad1aeb62_6
                value_114 = value_113 < 0.0
                if value_114:
                    value_115 = "-"
                else:
                    value_115 = ""
                local_t2p_l3413_019533262e_115 = value_115
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_117 = local_t2p_l3412_b398baef69_111
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117.get()
                    _stmt_stack[-1].append(value_118)
                    value_119 = len(value_118.cells)
                    value_120 = int(value_119) & ((1 << 64) - 1)
                    value_121 = float(value_120)
                    value_122 = local_t2p_l3405_f997643c6c_13
                    value_123 = value_121 > value_122
                    if value_123:
                        value_124 = 0.0
                    else:
                        value_125 = local_t2p_l3412_b398baef69_111
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = len(value_126.cells)
                        value_128 = int(value_127) & ((1 << 64) - 1)
                        value_129 = float(value_128)
                        value_130 = local_t2p_l3405_f997643c6c_13
                        value_131 = value_129 - value_130
                        value_132 = value_131 - 1.0
                        value_124 = value_132
                    local_t2p_l3414_fd6500aaad_132 = value_124
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_134 = local_t2p_l3414_fd6500aaad_132
                            value_135 = local_t2p_l3412_b398baef69_111
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            value_137 = len(value_136.cells)
                            value_138 = int(value_137) & ((1 << 64) - 1)
                            value_139 = float(value_138)
                            value_140 = value_134 < value_139
                            value_141 = value_140
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_141:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_142 = local_t2p_l3414_fd6500aaad_132
                                value_143 = local_t2p_l3412_b398baef69_111
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143.get()
                                _stmt_stack[-1].append(value_144)
                                value_145 = len(value_144.cells)
                                value_146 = int(value_145) & ((1 << 64) - 1)
                                value_147 = float(value_146)
                                value_148 = local_t2p_l3405_f997643c6c_13
                                value_149 = value_147 - value_148
                                value_150 = value_142 == value_149
                                if value_150:
                                    try:
                                        value_151 = local_t2p_l3413_019533262e_115
                                        value_152 = value_151 + "."
                                        local_t2p_l3413_019533262e_115 = value_152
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
                                value_153 = local_t2p_l3413_019533262e_115
                                value_154 = local_t2p_l3414_fd6500aaad_132
                                value_155 = value_154 < 0.0
                                if value_155:
                                    value_156 = "0"
                                else:
                                    value_157 = local_t2p_l3412_b398baef69_111
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l3414_fd6500aaad_132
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
                                    value_163 = value_162
                                    if math.isnan(value_163):
                                        value_163 = 0
                                    elif math.isinf(value_163):
                                        value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                    else:
                                        value_163 = int(value_163)
                                    value_164 = int(value_163) & ((1 << 64) - 1)
                                    if value_164 < 0 or value_164 >= len("0123456789"):
                                        raise PortableFault(1, None)
                                    value_165 = _roots.keep("0123456789"[value_164])
                                    value_156 = value_165
                                value_166 = value_153 + value_156
                                local_t2p_l3413_019533262e_115 = value_166
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_167 = local_t2p_l3414_fd6500aaad_132
                                value_168 = value_167 + 1.0
                                local_t2p_l3414_fd6500aaad_132 = value_168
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
                value_169 = local_t2p_l3413_019533262e_115
                value_170 = value_169
                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                _stmt_stack[-1].append(value_171)
                state._heap.poll()
                _roots.operands[0].append(value_171)
                return value_171
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb = False
def fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, local_t2p_l3476_289290005a_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb"
    global _linked_fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb, unit_232313f05355, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb = True
    with state._heap.frame(state, (local_t2p_l3476_289290005a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3476_289290005a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3476_289290005a_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3476_289290005a_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_10)
                        value_12 = value_11 + " is not iterable"
                        value_13 = "" + value_12
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_14)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3476_289290005a_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13396____e036c8a757(value_18, 0.0, 0.0, False))
                        local_t2p_l3477_56ed6d0db1_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l3477_56ed6d0db1_19)
                    value_22 = value_21
                local_t2p_l3478_580a49d891_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3478_580a49d891_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3478_580a49d891_22
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(29, [value_27])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_25, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = value_30
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_31,))
                _stmt_stack[-1].append(value_32)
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

_linked_fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb = False
def fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb(state):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb"
    global _linked_fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseFloatCache_15213___i_50e00b4dbb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_nativeAllocators_83418____9bca516b3c(state):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocators_83418____9bca516b3c"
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

def fn_t2p_rt_core_ts_wellKnownSymbols_115564___b1a08c2205(state):
    "Generated function: fn_t2p_rt_core_ts_wellKnownSymbols_115564___b1a08c2205"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l15_c11a0aeb31_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l15_c11a0aeb31_1)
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

def fn_t2p_rt_core_ts_uppercaseRows_187893___in_a15b7306f1(state):
    "Generated function: fn_t2p_rt_core_ts_uppercaseRows_187893___in_a15b7306f1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l18_8601e4b9fd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l18_8601e4b9fd_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea = False
def fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_269776_done___ini_b4c72ff0ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35 = False
def fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_270316_done___ini_c3b6c3ae35 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_270316____c960d3ddc3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069 = False
def fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_270525_done___ini_354316a069 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_270525____ebab91930d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef = False
def fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_271017_done___ini_621f986bef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013 = False
def fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_271060_done___ini_67a672b013 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_271060____54100570fc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171 = False
def fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_271379_done___ini_632ed5f171 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271379____8020889094(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb = False
def fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_272733_done___ini_aef80abecb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607 = False
def fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_272784_done___ini_6c438bf607 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251 = False
def fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_273517_done___ini_66a6297251 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273517____5230165d28(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187 = False
def fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_273615_done___ini_406050b187 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb = False
def fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_274098_done___ini_369dc91acb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947 = False
def fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274348_done___ini_522a9c4947 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c(state)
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

_linked_fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350 = False
def fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350(state):
    "Generated function: fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350"
    global _linked_fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakSetClassCache_289474__1c40e0f350 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_realmJobsRunning_401419___e5b97b465f(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmJobsRunning_401419___e5b97b465f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d = False
def fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_405285_done___ini_d00d9f0f5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_405285____cb7308b205(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd = False
def fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_406089_done___ini_c0244fd5fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_406089____52c7ee32ea(state)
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
