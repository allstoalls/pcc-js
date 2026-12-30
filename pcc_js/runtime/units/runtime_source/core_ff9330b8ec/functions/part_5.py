# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c = False
def fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1):
    "Generated function: fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c"
    global _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c = True
    with state._heap.frame(state, (local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l889_49782b2e23_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l890_81eec5714b_1.get()
                        if value_8:
                            value_10 = local_t2p_l889_49782b2e23_0.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            value_13 = value_12 + " is not defined"
                            value_14 = "" + value_13
                            value_9 = value_14
                        else:
                            value_15 = local_t2p_l889_49782b2e23_0.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            value_18 = value_17 + "' before initialization"
                            value_19 = "Cannot access '" + value_18
                            value_9 = value_19
                        value_20 = _Cell(value_9)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_20)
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
                value_22 = local_t2p_l889_49782b2e23_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.invoke()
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

_linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414 = False
def fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, local_t2p_l1023_c295018892_0, local_t2p_l1024_b77f686448_1, local_t2p_l1025_d9659c70bd_2, local_t2p_l1026_e9986fd524_3, local_t2p_l1027_13f322c0dc_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414"
    global _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414 = True
    with state._heap.frame(state, (local_t2p_l1023_c295018892_0, local_t2p_l1024_b77f686448_1, local_t2p_l1025_d9659c70bd_2, local_t2p_l1026_e9986fd524_3, local_t2p_l1027_13f322c0dc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l1023_c295018892_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                local_t2p_l1028_479a90378c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1028_479a90378c_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1028_479a90378c_9
                value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                value_13 = value_12 == 36
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l1024_b77f686448_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                    value_17 = value_16 == 4
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: Window named-property accessor definition needs its document protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
                        _stmt_stack[-1].append(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l1028_479a90378c_9
                value_21 = _storage._read_tag_bd2038ed2e069f(value_20, _roots.operands[-1])
                value_22 = value_21 == 16
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1028_479a90378c_9
                        if value_23.tag != 16:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(4)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1024_b77f686448_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_27)
                        state._heap.poll()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_28 = value_24.invoke(value_26, value_27, False, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l1028_479a90378c_9
                value_30 = _storage._read_tag_bd2038ed2e069f(value_29, _roots.operands[-1])
                value_31 = value_30 == 30
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l1024_b77f686448_1.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                    value_35 = value_34 == 4
                    value_32 = value_35
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l1028_479a90378c_9
                        if value_36.tag != 30:
                            raise PortableFault(1, None)
                        value_37 = value_36._read(1)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1024_b77f686448_1.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39.tag != 4:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_38, value_41)
                        local_t2p_l1029_2426763fb3_42 = value_42
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l1029_2426763fb3_42
                        value_45 = value_44 >= 0.0
                        if value_45:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l1028_479a90378c_9
                                if value_46.tag != 30:
                                    raise PortableFault(1, None)
                                value_47 = value_46._read(0)
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l1029_2426763fb3_42
                                value_50 = value_49
                                if math.isnan(value_50):
                                    value_50 = 0
                                elif math.isinf(value_50):
                                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                else:
                                    value_50 = int(value_50)
                                value_51 = int(value_50) & ((1 << 64) - 1)
                                if value_51 < 0 or value_51 >= len(value_48.cells):
                                    raise PortableFault(1, None)
                                value_52 = value_48.cells[value_51].get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(True)
                                _stmt_stack[-1].append(value_54)
                                value_55 = fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_53, value_54)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1024_b77f686448_1.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_58)
                        value_60 = value_59 + ""
                        value_61 = "Cannot redefine property: " + value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62)
                        _stmt_stack[-1].append(value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l1023_c295018892_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1024_b77f686448_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_65, value_68)
                local_t2p_l1030_27ce635381_69 = value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l1030_27ce635381_69
                value_72 = value_71 < 0.0
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l1023_c295018892_0.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = (value_75._fields[9].get() if value_75._addressed & (1 << 9) else value_75._fields[9])
                    value_77 = not (value_76)
                    value_73 = value_77
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1024_b77f686448_1.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_80)
                        value_82 = value_81 + ", object is not extensible"
                        value_83 = "Cannot add property " + value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_84)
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
                value_86 = local_t2p_l1030_27ce635381_69
                value_87 = value_86 >= 0.0
                if value_87:
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l1023_c295018892_0.get()
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_92 = local_t2p_l1030_27ce635381_69
                            value_93 = value_92
                            if math.isnan(value_93):
                                value_93 = 0
                            elif math.isinf(value_93):
                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                            else:
                                value_93 = int(value_93)
                            value_94 = int(value_93) & ((1 << 64) - 1)
                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                raise PortableFault(1, None)
                            value_95 = value_91.cells[value_94].get()
                            local_t2p_l1031_6529ea265b_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_95)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l1031_6529ea265b_95
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = (value_98._fields[4].get() if value_98._addressed & (1 << 4) else value_98._fields[4])
                            if value_99:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = local_t2p_l1025_d9659c70bd_2.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _storage._read_tag_722c8d56560652(value_100, _roots.operands[-1])
                                        value_102 = value_101 == 0
                                        if value_102:
                                            value_104 = local_t2p_l1031_6529ea265b_95
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104.get()
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _storage._copy_722c8d56560652(value_106, False)
                                            _stmt_stack[-1].append(value_107)
                                            value_103 = value_107
                                        else:
                                            value_108 = local_t2p_l1025_d9659c70bd_2.get()
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _storage._copy_722c8d56560652(value_108, False)
                                            _stmt_stack[-1].append(value_109)
                                            value_103 = value_109
                                        local_t2p_l1032_ef2c76b35d_109 = _roots.bind(_Cell(value_103))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_111 = local_t2p_l1026_e9986fd524_3.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _storage._read_tag_722c8d56560652(value_111, _roots.operands[-1])
                                        value_113 = value_112 == 0
                                        if value_113:
                                            value_115 = local_t2p_l1031_6529ea265b_95
                                            if value_115 is None:
                                                raise PortableFault(1, None)
                                            value_116 = value_115.get()
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = (value_116._fields[3].get() if value_116._addressed & (1 << 3) else value_116._fields[3])
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _storage._copy_722c8d56560652(value_117, False)
                                            _stmt_stack[-1].append(value_118)
                                            value_114 = value_118
                                        else:
                                            value_119 = local_t2p_l1026_e9986fd524_3.get()
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                                            _stmt_stack[-1].append(value_120)
                                            value_114 = value_120
                                        local_t2p_l1033_2226c52d3e_120 = _roots.bind(_Cell(value_114))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_122 = None
                                        try:
                                            value_124 = local_t2p_l1023_c295018892_0.get()
                                            _stmt_stack[-1].append(value_124)
                                            if value_124 is None:
                                                raise PortableFault(1, None)
                                            value_125 = value_124.get()
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                                            _stmt_stack[-1].append(value_126)
                                            if value_126 is None:
                                                raise PortableFault(1, None)
                                            value_127 = value_126.get()
                                            _stmt_stack[-1].append(value_127)
                                            value_123 = value_127
                                        except PortableFault as value_128:
                                            value_122 = value_128
                                            value_123 = None
                                        value_129 = local_t2p_l1030_27ce635381_69
                                        value_130 = value_129
                                        if math.isnan(value_130):
                                            value_130 = 0
                                        elif math.isinf(value_130):
                                            value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                        else:
                                            value_130 = int(value_130)
                                        value_131 = int(value_130) & ((1 << 64) - 1)
                                        def value_132():
                                            nonlocal local_t2p_l1030_27ce635381_69
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_133 = local_t2p_l1024_b77f686448_1.get()
                                                    value_134 = _storage._copy_722c8d56560652(value_133, False)
                                                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_136 = local_t2p_l1032_ef2c76b35d_109.get()
                                                    value_137 = _storage._copy_722c8d56560652(value_136, False)
                                                    value_138 = local_t2p_l1033_2226c52d3e_120.get()
                                                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                                                    value_140 = local_t2p_l1027_13f322c0dc_4.get()
                                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_134, value_135, value_137, value_139, True, value_140, False, True, "")
                                                    local_t2p_l1034_89709077ed_141 = _roots.bind(_Cell(value_141))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_143 = _roots.keep(local_t2p_l1034_89709077ed_141)
                                                value_144 = value_143
                                            return value_144
                                        value_145 = _roots.keep(value_132())
                                        if value_122 is not None:
                                            raise value_122
                                        if value_131 < 0 or value_131 >= len(value_123.cells):
                                            raise PortableFault(1, None)
                                        value_123.cells[value_131].value = value_145
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_146 = None
                            try:
                                value_148 = local_t2p_l1023_c295018892_0.get()
                                _stmt_stack[-1].append(value_148)
                                if value_148 is None:
                                    raise PortableFault(1, None)
                                value_149 = value_148.get()
                                _stmt_stack[-1].append(value_149)
                                value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                _stmt_stack[-1].append(value_150)
                                if value_150 is None:
                                    raise PortableFault(1, None)
                                value_151 = value_150.get()
                                _stmt_stack[-1].append(value_151)
                                value_147 = value_151
                            except PortableFault as value_152:
                                value_146 = value_152
                                value_147 = None
                            value_153 = local_t2p_l1030_27ce635381_69
                            value_154 = value_153
                            if math.isnan(value_154):
                                value_154 = 0
                            elif math.isinf(value_154):
                                value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                            else:
                                value_154 = int(value_154)
                            value_155 = int(value_154) & ((1 << 64) - 1)
                            with _roots.heap.scope_context:
                                try:
                                    value_156 = local_t2p_l1024_b77f686448_1.get()
                                    value_157 = _storage._copy_722c8d56560652(value_156, False)
                                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_159 = local_t2p_l1025_d9659c70bd_2.get()
                                    value_160 = _storage._copy_722c8d56560652(value_159, False)
                                    value_161 = local_t2p_l1026_e9986fd524_3.get()
                                    value_162 = _storage._copy_722c8d56560652(value_161, False)
                                    value_163 = local_t2p_l1027_13f322c0dc_4.get()
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_157, value_158, value_160, value_162, True, value_163, False, True, "")
                                    local_t2p_l1035_96afe2a29e_164 = _roots.bind(_Cell(value_164))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_166 = _roots.keep(local_t2p_l1035_96afe2a29e_164)
                                value_167 = value_166
                            if value_146 is not None:
                                raise value_146
                            if value_155 < 0 or value_155 >= len(value_147.cells):
                                raise PortableFault(1, None)
                            value_147.cells[value_155].value = value_167
                        except (_Return, _Thrown) as _stmt_error:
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
                value_168 = local_t2p_l1023_c295018892_0.get()
                _stmt_stack[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _stmt_stack[-1].append(value_169)
                value_170 = (value_169._fields[3].get() if value_169._addressed & (1 << 3) else value_169._fields[3])
                _stmt_stack[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                with _roots.heap.scope_context:
                    try:
                        value_172 = local_t2p_l1024_b77f686448_1.get()
                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_175 = local_t2p_l1025_d9659c70bd_2.get()
                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                        value_177 = local_t2p_l1026_e9986fd524_3.get()
                        value_178 = _storage._copy_722c8d56560652(value_177, False)
                        value_179 = local_t2p_l1027_13f322c0dc_4.get()
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_173, value_174, value_176, value_178, True, value_179, False, True, "")
                        local_t2p_l1036_fc230e2556_180 = _roots.bind(_Cell(value_180))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = _roots.keep(local_t2p_l1036_fc230e2556_180)
                    value_183 = value_182
                value_184 = value_171.capacity
                try:
                    value_171.cells.append(_Cell(value_183))
                    value_185 = len(value_171.cells)
                    value_171.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                    if value_171.capacity != value_184:
                        value_171.owner = object()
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

def fn_t2p_rt_core_ts_word_53395____2b587074f6(state, local_t2p_l1138_803c20f5a9_0, local_t2p_l1139_adc0719576_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_word_53395____2b587074f6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l1138_803c20f5a9_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = local_t2p_l1139_adc0719576_1.get()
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
            value_9 = local_t2p_l1138_803c20f5a9_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = local_t2p_l1139_adc0719576_1.get()
            value_12 = value_11 + 1.0
            value_13 = value_12
            if math.isnan(value_13):
                value_13 = 0
            elif math.isinf(value_13):
                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
            else:
                value_13 = int(value_13)
            value_14 = int(value_13) & ((1 << 64) - 1)
            if value_14 < 0 or value_14 >= len(value_10.cells):
                raise PortableFault(1, None)
            value_15 = value_10.cells[value_14].get()
            value_16 = value_15 * 256.0
            value_17 = value_8 + value_16
            value_18 = local_t2p_l1138_803c20f5a9_0.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18.get()
            value_20 = local_t2p_l1139_adc0719576_1.get()
            value_21 = value_20 + 2.0
            value_22 = value_21
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            if value_23 < 0 or value_23 >= len(value_19.cells):
                raise PortableFault(1, None)
            value_24 = value_19.cells[value_23].get()
            value_25 = value_24 * 65536.0
            value_26 = value_17 + value_25
            value_27 = local_t2p_l1138_803c20f5a9_0.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27.get()
            value_29 = local_t2p_l1139_adc0719576_1.get()
            value_30 = value_29 + 3.0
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
            value_34 = value_33 * 16777216.0
            value_35 = value_26 + value_34
            _leaf_result = value_35
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1138_803c20f5a9_0, local_t2p_l1139_adc0719576_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b = False
def fn_t2p_rt_core_ts_wideRead_53920____dd6911182b(state, local_t2p_l1150_5c304d2740_0, local_t2p_l1151_df4acaaa09_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_wideRead_53920____dd6911182b"
    global _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_wideRead_53920____dd6911182b = True
    with state._heap.frame(state, (local_t2p_l1150_5c304d2740_0, local_t2p_l1151_df4acaaa09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l1150_5c304d2740_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l1152_98e9b8f484_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1150_5c304d2740_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = local_t2p_l1151_df4acaaa09_1.get()
                value_13 = local_t2p_l1150_5c304d2740_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_16)
                value_18 = value_12 * value_17
                value_19 = value_11 + value_18
                local_t2p_l1153_6cd3bb7472_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1152_98e9b8f484_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1153_6cd3bb7472_19
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_core_ts_word_53395____2b587074f6(state, value_22, value_24)
                local_t2p_l1154_e0e91b4285_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1150_5c304d2740_0.get()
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
                        value_31 = local_t2p_l1154_e0e91b4285_25
                        value_32 = value_31 >= 2147483648.0
                        if value_32:
                            value_34 = local_t2p_l1154_e0e91b4285_25
                            value_35 = value_34 - 4294967296.0
                            value_33 = value_35
                        else:
                            value_36 = local_t2p_l1154_e0e91b4285_25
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
                value_37 = local_t2p_l1150_5c304d2740_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                value_40 = value_39 == 2.0
                if value_40:
                    try:
                        value_41 = local_t2p_l1154_e0e91b4285_25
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
                value_42 = local_t2p_l1152_98e9b8f484_7
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1153_6cd3bb7472_19
                value_45 = value_44 + 4.0
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = fn_t2p_rt_core_ts_word_53395____2b587074f6(state, value_43, value_46)
                local_t2p_l1155_4e1c5f6b6a_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1155_4e1c5f6b6a_47
                value_50 = value_49 >= 2147483648.0
                if value_50:
                    value_52 = -(1.0)
                    value_51 = value_52
                else:
                    value_51 = 1.0
                local_t2p_l1156_b2736ff5fa_52 = value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1156_b2736ff5fa_52
                value_55 = value_54 < 0.0
                if value_55:
                    value_57 = local_t2p_l1155_4e1c5f6b6a_47
                    value_58 = value_57 - 2147483648.0
                    value_56 = value_58
                else:
                    value_59 = local_t2p_l1155_4e1c5f6b6a_47
                    value_56 = value_59
                local_t2p_l1157_6c11c070c5_59 = value_56
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l1157_6c11c070c5_59
                if 1048576.0 == 0.0:
                    value_62 = float('nan')
                else:
                    try:
                        value_62 = math.fmod(value_61, 1048576.0)
                    except ValueError:
                        value_62 = float('nan')
                local_t2p_l1158_8d21511e14_62 = value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_64 = local_t2p_l1157_6c11c070c5_59
                value_65 = local_t2p_l1158_8d21511e14_62
                value_66 = value_64 - value_65
                if 1048576.0 == 0.0:
                    value_67 = float('nan') if value_66 == 0.0 or math.isnan(value_66) else math.copysign(float('inf'), value_66 * math.copysign(1.0, 1048576.0))
                else:
                    value_67 = value_66 / 1048576.0
                local_t2p_l1159_12f04476ea_67 = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = local_t2p_l1158_8d21511e14_62
                value_70 = value_69 * 4294967296.0
                value_71 = local_t2p_l1154_e0e91b4285_25
                value_72 = value_70 + value_71
                if 4503599627370496.0 == 0.0:
                    value_73 = float('nan') if value_72 == 0.0 or math.isnan(value_72) else math.copysign(float('inf'), value_72 * math.copysign(1.0, 4503599627370496.0))
                else:
                    value_73 = value_72 / 4503599627370496.0
                local_t2p_l1160_6c8c034605_73 = value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l1159_12f04476ea_67
                value_76 = value_75 == 2047.0
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l1160_6c8c034605_73
                        value_78 = value_77 == 0.0
                        if value_78:
                            value_80 = local_t2p_l1156_b2736ff5fa_52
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
                value_83 = local_t2p_l1159_12f04476ea_67
                value_84 = value_83 == 0.0
                if value_84:
                    value_86 = local_t2p_l1156_b2736ff5fa_52
                    value_87 = local_t2p_l1160_6c8c034605_73
                    value_88 = value_86 * value_87
                    value_89 = -(1022.0)
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_73e301235121.fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_90)
                    value_92 = value_88 * value_91
                    value_85 = value_92
                else:
                    value_93 = local_t2p_l1156_b2736ff5fa_52
                    value_94 = local_t2p_l1160_6c8c034605_73
                    value_95 = 1.0 + value_94
                    value_96 = value_93 * value_95
                    value_97 = local_t2p_l1159_12f04476ea_67
                    value_98 = value_97 - 1023.0
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_73e301235121.fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_99)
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

_linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e = False
def fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e"
    global _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e = True
    with state._heap.frame(state, (local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l1178_c094519707_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                    value_13 = value_12 == 33
                    value_7 = value_13
                if value_7:
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l1178_c094519707_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                            if value_17.tag != 33:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            local_t2p_l1181_a60fc97425_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1181_a60fc97425_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l1181_a60fc97425_18
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l1179_e093c216ba_1.get()
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, value_23, value_25)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1180_69ee3a64e9_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, value_21, value_27, value_30)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1179_e093c216ba_1.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, value_36)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1180_69ee3a64e9_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_34, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a(state, local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1):
    "Generated function: fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l1270_8ea8a6f395_0.get()
            value_4 = _storage._copy_722c8d56560652(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22 = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22(state, local_t2p_l1397_5bbd5d7212_0, local_t2p_l1398_3ea74f2555_1, local_t2p_l1399_366d1f1bdd_2, local_t2p_l1400_13202c67ed_3):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22"
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22 = True
    with state._heap.frame(state, (local_t2p_l1397_5bbd5d7212_0, local_t2p_l1398_3ea74f2555_1, local_t2p_l1399_366d1f1bdd_2, local_t2p_l1400_13202c67ed_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1397_5bbd5d7212_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1398_3ea74f2555_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1399_366d1f1bdd_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1400_13202c67ed_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, value_6, value_7, value_9, value_11, value_14)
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

_linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a = False
def fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a(state, local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3):
    "Generated function: fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a"
    global _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a = True
    with state._heap.frame(state, (local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1455_12aa55b642_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 7
                if value_7:
                    value_9 = local_t2p_l1455_12aa55b642_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                else:
                    value_11 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                    _stmt_stack[-1].append(value_13)
                    value_8 = value_13
                local_t2p_l1457_fed9838c88_13 = value_8
                _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1457_fed9838c88_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1453_f235627b99_0.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1454_ea662182fb_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1455_12aa55b642_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [value_19, value_21, value_24])
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_17, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = value_27
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_28,))
                _stmt_stack[-1].append(value_29)
                local_t2p_l1458_85e10000f8_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1458_85e10000f8_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1458_85e10000f8_29
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("name")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1453_f235627b99_0.get()
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, value_34, value_38, value_39, value_40, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1458_85e10000f8_29
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1456_c9ca9afa10_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = value_47
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, value_46, value_50, value_51, value_52, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1456_c9ca9afa10_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("constructor")
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1458_85e10000f8_29
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_56, value_57, value_60, value_61, value_62, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l1458_85e10000f8_29
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e = False
def fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1, local_t2p_l1525_6ce5f32d6a_2, local_t2p_l1526_ae5860fdbb_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e = True
    with state._heap.frame(state, (local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1, local_t2p_l1525_6ce5f32d6a_2, local_t2p_l1526_ae5860fdbb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1523_60ece38d42_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1523_60ece38d42_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1523_60ece38d42_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l1523_60ece38d42_0.get()
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                            value_20 = _storage._copy_bd2038ed2e069f(value_19, False)
                            local_t2p_l1527_b5c3df7bb0_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1527_b5c3df7bb0_20
                            value_23 = _storage._read_tag_bd2038ed2e069f(value_22, _roots.operands[-1])
                            value_24 = value_23 == 6
                            if value_24:
                                _stmt_stack.append([])
                                try:
                                    value_25 = _Cell("t2p: bound super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_27 = local_t2p_l1527_b5c3df7bb0_20
                            value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                            value_29 = value_28 == 5
                            if value_29:
                                _stmt_stack.append([])
                                try:
                                    value_30 = _Cell("t2p: source function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                                    _stmt_stack[-1].append(value_31)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_32 = local_t2p_l1527_b5c3df7bb0_20
                            value_33 = _storage._read_tag_bd2038ed2e069f(value_32, _roots.operands[-1])
                            value_34 = value_33 == 10
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l1527_b5c3df7bb0_20
                                    if value_35.tag != 10:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(2)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1524_0d5aecad37_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l1525_6ce5f32d6a_2.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_36.invoke(value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l1524_0d5aecad37_1.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100484____33c71a2647(state, value_41, value_44)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_46 = local_t2p_l1527_b5c3df7bb0_20
                            value_47 = _storage._read_tag_bd2038ed2e069f(value_46, _roots.operands[-1])
                            value_48 = value_47 == 11
                            if value_48:
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l1527_b5c3df7bb0_20
                                    if value_49.tag != 11:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(1)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l1524_0d5aecad37_1.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l1525_6ce5f32d6a_2.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l1526_ae5860fdbb_3.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_50.invoke(value_52, value_53, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l1524_0d5aecad37_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_superResult_100484____33c71a2647(state, value_57, value_60)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_62 = _Cell("Super constructor is not a constructor")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62)
                _stmt_stack[-1].append(value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e = False
def fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e(state, local_t2p_l1595_1da9b876fe_0, local_t2p_l1596_c4e2ed7e59_1):
    "Generated function: fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e"
    global _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e = True
    with state._heap.frame(state, (local_t2p_l1595_1da9b876fe_0, local_t2p_l1596_c4e2ed7e59_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1595_1da9b876fe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_6)
                        state._heap.poll()
                        raise _Return(value_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1595_1da9b876fe_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_absentStack_106089____a2ffa7fadc.get()
                _stmt_stack[-1].append(value_10)
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_7.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l1597_81ec187a82_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1597_81ec187a82_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1597_81ec187a82_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17:
                    try:
                        value_18 = None
                        try:
                            value_20 = local_t2p_l1597_81ec187a82_13
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_19 = value_21
                        except PortableFault as value_22:
                            value_18 = value_22
                            value_19 = None
                        if value_18 is not None:
                            raise value_18
                        value_19._cell(0).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_25 = None
                                    try:
                                        value_27 = local_t2p_l1597_81ec187a82_13
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_26 = value_28
                                    except PortableFault as value_29:
                                        value_25 = value_29
                                        value_26 = None
                                    value_30 = local_t2p_l1595_1da9b876fe_0.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l1597_81ec187a82_13
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_formatSourceStack_107022__cedbb99661(state, value_32, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    if value_25 is not None:
                                        raise value_25
                                    value_26._cell(1).value = _storage._store_722c8d56560652(value_26._cell(1).value, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = None
                                    try:
                                        value_38 = local_t2p_l1597_81ec187a82_13
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_37 = value_39
                                    except PortableFault as value_40:
                                        value_36 = value_40
                                        value_37 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_41 = _Vector([], 0)
                                            local_t2p_l1598_3960fbc2a8_41 = _roots.bind(_Cell(value_41))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_43 = _roots.keep(local_t2p_l1598_3960fbc2a8_41)
                                        value_44 = value_43
                                    if value_36 is not None:
                                        raise value_36
                                    value_37._cell(3).value = value_44
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = None
                                    try:
                                        value_47 = local_t2p_l1597_81ec187a82_13
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_46 = value_48
                                    except PortableFault as value_49:
                                        value_45 = value_49
                                        value_46 = None
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_50)
                                    state._heap.poll()
                                    if value_45 is not None:
                                        raise value_45
                                    value_46._cell(2).value = _storage._store_722c8d56560652(value_46._cell(2).value, value_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_24:
                                if value_24.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1599_184872641d_50 = _roots.bind(_Cell(value_24.value))
                                        try:
                                            value_52 = None
                                            try:
                                                value_54 = local_t2p_l1597_81ec187a82_13
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                value_53 = value_55
                                            except PortableFault as value_56:
                                                value_52 = value_56
                                                value_53 = None
                                            if value_52 is not None:
                                                raise value_52
                                            value_53._cell(0).value = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_57 = local_t2p_l1599_184872641d_50.get()
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _storage._copy_722c8d56560652(value_57, False)
                                            _stmt_stack[-1].append(value_58)
                                            raise _Thrown("_exception_722c8d56560652", value_58, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_24:
                            value_23 = value_24
                        if not isinstance(value_23, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_23):
                                    pass
                            except BaseException as value_24:
                                value_23 = value_24
                        if value_23 is not None:
                            raise value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l1597_81ec187a82_13
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                raise _Return(value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l1654_2f434f69d8_0.get()
            value_4 = _storage._read_tag_722c8d56560652(value_3, None)
            value_5 = value_4 == 4
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l1654_2f434f69d8_0.get()
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = local_t2p_l1655_2e621b3027_1.get()
                value_10 = value_8 == value_9
                value_6 = value_10
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda = False
def fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda(state, local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1):
    "Generated function: fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda"
    global _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda = True
    with state._heap.frame(state, (local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1682_9317f877b3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, value_9)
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

_linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0 = False
def fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, local_t2p_l1706_072e590982_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0"
    global _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0 = True
    with state._heap.frame(state, (local_t2p_l1706_072e590982_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1706_072e590982_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_4)
                local_t2p_l1707_3c87365ab9_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1706_072e590982_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 3
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l1706_072e590982_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 == 2
                    value_10 = value_13
                value_14 = value_10
                if not value_10:
                    value_15 = local_t2p_l1706_072e590982_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                    value_17 = value_16 == 1
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1707_3c87365ab9_5
                        value_19 = local_t2p_l1706_072e590982_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21)
                        value_23 = " " + value_22
                        value_24 = value_18 + value_23
                        local_t2p_l1707_3c87365ab9_5 = value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l1706_072e590982_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 4
                if value_27:
                    try:
                        value_28 = local_t2p_l1707_3c87365ab9_5
                        value_29 = local_t2p_l1706_072e590982_0.get()
                        if value_29.tag != 4:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        value_31 = " \"" + value_30
                        value_32 = value_31 + "\""
                        value_33 = value_28 + value_32
                        local_t2p_l1707_3c87365ab9_5 = value_33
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
                value_34 = local_t2p_l1707_3c87365ab9_5
                value_35 = value_34 + " is not a function"
                return value_35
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

_linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d = False
def fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, local_t2p_l1793_b2f3ee854f_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d"
    global _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d = True
    with state._heap.frame(state, (local_t2p_l1793_b2f3ee854f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1793_b2f3ee854f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l1793_b2f3ee854f_0.get()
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
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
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

_linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0 = False
def fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, local_t2p_l1797_583abe6cce_0, local_t2p_l1798_f92d3c0738_1):
    "Generated function: fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0"
    global _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0 = True
    with state._heap.frame(state, (local_t2p_l1797_583abe6cce_0, local_t2p_l1798_f92d3c0738_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1798_f92d3c0738_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7)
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

_linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6 = False
def fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6(state):
    "Generated function: fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6"
    global _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = "Boolean"
                            def value_9():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0, invoke, clone, state._function_code(fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = value_10
                            _stmt_stack[-1].append(value_11)
                            def value_12():
                                def invoke(argument0, argument1):
                                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_12()
                                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56), (state, ))
                            value_13 = _roots.keep(value_12())
                            value_14 = value_13
                            _stmt_stack[-1].append(value_14)
                            value_15 = ""
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_8, value_11, value_14, value_15,))
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l1809_c7c1522d57_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l1809_c7c1522d57_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1809_c7c1522d57_20
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l1809_c7c1522d57_20
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.value, value_29)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1809_c7c1522d57_20
                            value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                            value_32 = value_31 == 7
                            if value_32:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1809_c7c1522d57_20
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, value_36, value_40, value_41, value_42, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_45 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("constructor")
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1809_c7c1522d57_20
                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_46, value_47, value_50, value_51, value_52, value_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("toString")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("toString")
                            _stmt_stack[-1].append(value_58)
                            def value_59():
                                def invoke(argument0, argument1):
                                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_59()
                                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7), (state, ))
                            value_60 = _roots.keep(value_59())
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_58, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(False)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(True)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_56, value_57, value_63, value_64, value_65, value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_68 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_71)
                            def value_72():
                                def invoke(argument0, argument1):
                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_72()
                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c), (state, ))
                            value_73 = _roots.keep(value_72())
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_71, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(False)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(True)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_69, value_70, value_76, value_77, value_78, value_79)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_81 = state.global_t2p_rt_core_ts_booleanGlobalCache_15280__231e0bf5a8.get()
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d = False
def fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d(state, local_t2p_l1948_3a6e1f72a0_0, local_t2p_l1949_63bca7a4ee_1):
    "Generated function: fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d"
    global _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d, unit_524762336638, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d = True
    with state._heap.frame(state, (local_t2p_l1948_3a6e1f72a0_0, local_t2p_l1949_63bca7a4ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1949_63bca7a4ee_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, value_4)
                local_t2p_l1950_d33c759ad1_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1950_d33c759ad1_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1948_3a6e1f72a0_0.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                        if value_11:
                            value_13 = "-1"
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_13,))
                            _stmt_stack[-1].append(value_14)
                            value_12 = value_14
                        else:
                            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
                            _stmt_stack[-1].append(value_15)
                            value_12 = value_15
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
                value_16 = local_t2p_l1948_3a6e1f72a0_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1948_3a6e1f72a0_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1950_d33c759ad1_5
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_20, value_28)
                        _stmt_stack[-1].append(value_29)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l1948_3a6e1f72a0_0.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Cell(1.0)
                        value_35 = _Vector([value_34], 1)
                        local_t2p_l1951_7cd0ef6037_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l1951_7cd0ef6037_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_33, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1950_d33c759ad1_5
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_41, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l1952_f207d3ada9_44 = value_44
                _roots.scopes[-1].append(local_t2p_l1952_f207d3ada9_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1952_f207d3ada9_44
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = _Cell(1.0)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l1953_75368baa4c_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1953_75368baa4c_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_48, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_46, value_56)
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

_linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781 = False
def fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, local_t2p_l1964_7d83f17a53_0, local_t2p_l1965_cec1d26e1f_1, local_t2p_l1966_03eb18d02c_2):
    "Generated function: fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781"
    global _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781, unit_232313f05355, unit_524762336638, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781 = True
    with state._heap.frame(state, (local_t2p_l1964_7d83f17a53_0, local_t2p_l1965_cec1d26e1f_1, local_t2p_l1966_03eb18d02c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1965_cec1d26e1f_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1967_f4d726422e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1967_f4d726422e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1966_03eb18d02c_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1968_aa7fe8e065_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1968_aa7fe8e065_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1964_7d83f17a53_0.get()
                value_13 = value_12 == "Add"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1967_f4d726422e_6
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1967_f4d726422e_6
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1968_aa7fe8e065_10
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1968_aa7fe8e065_10
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_17, value_21, value_25, value_29)
                        _stmt_stack[-1].append(value_30)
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
                value_31 = local_t2p_l1964_7d83f17a53_0.get()
                value_32 = value_31 == "Sub"
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1967_f4d726422e_6
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1967_f4d726422e_6
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1968_aa7fe8e065_10
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                        value_44 = not (value_43)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l1968_aa7fe8e065_10
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_36, value_40, value_45, value_49)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1964_7d83f17a53_0.get()
                value_52 = value_51 == "Mul"
                if value_52:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l1967_f4d726422e_6
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l1968_aa7fe8e065_10
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, value_54, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l1969_f58017f353_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l1969_f58017f353_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l1969_f58017f353_57
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l1969_f58017f353_57
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_62, value_66)
                            _stmt_stack[-1].append(value_67)
                            _roots.operands[0].append(value_67)
                            return value_67
                        except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l1964_7d83f17a53_0.get()
                value_69 = value_68 == "Div"
                value_70 = value_69
                if not value_69:
                    value_71 = local_t2p_l1964_7d83f17a53_0.get()
                    value_72 = value_71 == "Rem"
                    value_70 = value_72
                if value_70:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l1968_aa7fe8e065_10
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                            _stmt_stack[-1].append(value_75)
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = len(value_76.cells)
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_79 == 0.0
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("Division by zero")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_85)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l1967_f4d726422e_6
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l1968_aa7fe8e065_10
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_90, value_94)
                            value_96 = value_95 < 0.0
                            if value_96:
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l1964_7d83f17a53_0.get()
                                    value_98 = value_97 == "Div"
                                    if value_98:
                                        value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
                                        _stmt_stack[-1].append(value_100)
                                        value_99 = value_100
                                    else:
                                        value_101 = local_t2p_l1967_f4d726422e_6
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1967_f4d726422e_6
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_104, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_99 = value_109
                                    _roots.operands[0].append(value_99)
                                    return value_99
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_110 = local_t2p_l1967_f4d726422e_6
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1968_aa7fe8e065_10
                            if value_114 is None:
                                raise PortableFault(1, None)
                            value_115 = value_114.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46(state, value_113, value_117)
                            _stmt_stack[-1].append(value_118)
                            local_t2p_l1970_b71adb3bff_118 = value_118
                            _roots.scopes[-1].append(local_t2p_l1970_b71adb3bff_118)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l1964_7d83f17a53_0.get()
                            value_121 = value_120 == "Div"
                            if value_121:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l1967_f4d726422e_6
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                                    value_125 = local_t2p_l1968_aa7fe8e065_10
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                                    value_128 = value_124 != value_127
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1970_b71adb3bff_118
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_129, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    _roots.operands[0].append(value_134)
                                    return value_134
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_135 = local_t2p_l1967_f4d726422e_6
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l1970_b71adb3bff_118
                            if value_139 is None:
                                raise PortableFault(1, None)
                            value_140 = value_139.get()
                            _stmt_stack[-1].append(value_140)
                            value_141 = (value_140._fields[1].get() if value_140._addressed & (1 << 1) else value_140._fields[1])
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_138, value_142)
                            _stmt_stack[-1].append(value_143)
                            _roots.operands[0].append(value_143)
                            return value_143
                        except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l1964_7d83f17a53_0.get()
                value_145 = value_144 == "Exp"
                if value_145:
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l1967_f4d726422e_6
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l1968_aa7fe8e065_10
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_232313f05355.fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b(state, value_147, value_149)
                        _stmt_stack[-1].append(value_150)
                        _roots.operands[0].append(value_150)
                        return value_150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l1964_7d83f17a53_0.get()
                value_152 = value_151 == "Shl"
                value_153 = value_152
                if not value_152:
                    value_154 = local_t2p_l1964_7d83f17a53_0.get()
                    value_155 = value_154 == "Sar"
                    value_153 = value_155
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l1968_aa7fe8e065_10
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                        _stmt_stack[-1].append(value_158)
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = len(value_159.cells)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        value_162 = float(value_161)
                        value_163 = value_162 == 0.0
                        value_164 = value_163
                        if not value_163:
                            value_165 = local_t2p_l1967_f4d726422e_6
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            _stmt_stack[-1].append(value_166)
                            value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                            _stmt_stack[-1].append(value_167)
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            _stmt_stack[-1].append(value_168)
                            value_169 = len(value_168.cells)
                            value_170 = int(value_169) & ((1 << 64) - 1)
                            value_171 = float(value_170)
                            value_172 = value_171 == 0.0
                            value_164 = value_172
                        if value_164:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l1967_f4d726422e_6
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l1967_f4d726422e_6
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_176, value_180)
                                _stmt_stack[-1].append(value_181)
                                _roots.operands[0].append(value_181)
                                return value_181
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_182 = local_t2p_l1964_7d83f17a53_0.get()
                        value_183 = value_182 == "Shl"
                        value_184 = local_t2p_l1968_aa7fe8e065_10
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184.get()
                        value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                        value_187 = value_183 != value_186
                        local_t2p_l1971_717629dd55_187 = value_187
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l1971_717629dd55_187
                        if value_189:
                            value_191 = local_t2p_l1967_f4d726422e_6
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l1968_aa7fe8e065_10
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            _stmt_stack[-1].append(value_194)
                            value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082(state, value_192, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_190 = value_197
                        else:
                            value_198 = local_t2p_l1967_f4d726422e_6
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = local_t2p_l1968_aa7fe8e065_10
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = fn_t2p_rt_core_ts_bigintRightByAbsolute_151_30dcd46c7d(state, value_199, value_203)
                            _stmt_stack[-1].append(value_204)
                            value_190 = value_204
                        _roots.operands[0].append(value_190)
                        return value_190
                    except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l1964_7d83f17a53_0.get()
                value_206 = value_205 == "Shr"
                if value_206:
                    _stmt_stack.append([])
                    try:
                        value_207 = _Cell("BigInts have no unsigned right shift, use >> instead")
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_207)
                        _stmt_stack[-1].append(value_208)
                        _roots.operands[0].append(value_208)
                        return value_208
                    except (_Return, _Thrown) as _stmt_error:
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
                value_209 = local_t2p_l1964_7d83f17a53_0.get()
                value_210 = value_209 == "And"
                value_211 = value_210
                if not value_210:
                    value_212 = local_t2p_l1964_7d83f17a53_0.get()
                    value_213 = value_212 == "Or"
                    value_211 = value_213
                value_214 = value_211
                if not value_211:
                    value_215 = local_t2p_l1964_7d83f17a53_0.get()
                    value_216 = value_215 == "Xor"
                    value_214 = value_216
                if value_214:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l1964_7d83f17a53_0.get()
                            value_218 = value_217 == "And"
                            value_219 = value_218
                            if value_218:
                                value_220 = local_t2p_l1967_f4d726422e_6
                                if value_220 is None:
                                    raise PortableFault(1, None)
                                value_221 = value_220.get()
                                _stmt_stack[-1].append(value_221)
                                value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                value_219 = value_222
                            value_223 = value_219
                            if value_219:
                                value_224 = local_t2p_l1968_aa7fe8e065_10
                                if value_224 is None:
                                    raise PortableFault(1, None)
                                value_225 = value_224.get()
                                _stmt_stack[-1].append(value_225)
                                value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                                value_223 = value_226
                            value_227 = value_223
                            if not value_223:
                                value_228 = local_t2p_l1964_7d83f17a53_0.get()
                                value_229 = value_228 == "Xor"
                                value_230 = value_229
                                if value_229:
                                    value_231 = local_t2p_l1967_f4d726422e_6
                                    if value_231 is None:
                                        raise PortableFault(1, None)
                                    value_232 = value_231.get()
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                    value_234 = local_t2p_l1968_aa7fe8e065_10
                                    if value_234 is None:
                                        raise PortableFault(1, None)
                                    value_235 = value_234.get()
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = (value_235._fields[0].get() if value_235._addressed & (1 << 0) else value_235._fields[0])
                                    value_237 = value_233 != value_236
                                    value_230 = value_237
                                value_227 = value_230
                            if value_227:
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l1967_f4d726422e_6
                                    if value_238 is None:
                                        raise PortableFault(1, None)
                                    value_239 = value_238.get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = (value_239._fields[1].get() if value_239._addressed & (1 << 1) else value_239._fields[1])
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_241)
                                    local_t2p_l1972_777f13de07_242 = value_242
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l1968_aa7fe8e065_10
                                    if value_244 is None:
                                        raise PortableFault(1, None)
                                    value_245 = value_244.get()
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_247)
                                    local_t2p_l1973_2f094d1985_248 = value_248
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_250 = local_t2p_l1972_777f13de07_242
                                    value_251 = local_t2p_l1973_2f094d1985_248
                                    value_252 = value_250 > value_251
                                    if value_252:
                                        value_254 = local_t2p_l1972_777f13de07_242
                                        value_253 = value_254
                                    else:
                                        value_255 = local_t2p_l1973_2f094d1985_248
                                        value_253 = value_255
                                    value_256 = value_253 + 1.0
                                    value_257 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577.get()
                                    value_258 = value_256 > value_257
                                    if value_258:
                                        def value_259():
                                            nonlocal local_t2p_l1972_777f13de07_242, local_t2p_l1973_2f094d1985_248
                                            with _roots.heap.statement_context:
                                                value_260 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                                                _stmt_stack[-1].append(value_260)
                                                _roots.operands[0].append(value_260)
                                                return (value_260,)
                                        _forwarded = value_259()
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
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_261 = local_t2p_l1964_7d83f17a53_0.get()
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = local_t2p_l1967_f4d726422e_6
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263.get()
                            _stmt_stack[-1].append(value_264)
                            value_265 = (value_264._fields[0].get() if value_264._addressed & (1 << 0) else value_264._fields[0])
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = local_t2p_l1967_f4d726422e_6
                            if value_267 is None:
                                raise PortableFault(1, None)
                            value_268 = value_267.get()
                            _stmt_stack[-1].append(value_268)
                            value_269 = (value_268._fields[1].get() if value_268._addressed & (1 << 1) else value_268._fields[1])
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l1968_aa7fe8e065_10
                            if value_271 is None:
                                raise PortableFault(1, None)
                            value_272 = value_271.get()
                            _stmt_stack[-1].append(value_272)
                            value_273 = (value_272._fields[0].get() if value_272._addressed & (1 << 0) else value_272._fields[0])
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = local_t2p_l1968_aa7fe8e065_10
                            if value_275 is None:
                                raise PortableFault(1, None)
                            value_276 = value_275.get()
                            _stmt_stack[-1].append(value_276)
                            value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc(state, value_262, value_266, value_270, value_274, value_278)
                            _stmt_stack[-1].append(value_279)
                            local_t2p_l1974_d7cbbe605a_279 = value_279
                            _roots.scopes[-1].append(local_t2p_l1974_d7cbbe605a_279)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_281 = local_t2p_l1974_d7cbbe605a_279
                            if value_281 is None:
                                raise PortableFault(1, None)
                            value_282 = value_281.get()
                            _stmt_stack[-1].append(value_282)
                            value_283 = (value_282._fields[0].get() if value_282._addressed & (1 << 0) else value_282._fields[0])
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = local_t2p_l1974_d7cbbe605a_279
                            if value_285 is None:
                                raise PortableFault(1, None)
                            value_286 = value_285.get()
                            _stmt_stack[-1].append(value_286)
                            value_287 = (value_286._fields[1].get() if value_286._addressed & (1 << 1) else value_286._fields[1])
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_284, value_288)
                            _stmt_stack[-1].append(value_289)
                            _roots.operands[0].append(value_289)
                            return value_289
                        except (_Return, _Thrown) as _stmt_error:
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
                value_290 = local_t2p_l1964_7d83f17a53_0.get()
                value_291 = "t2p: unknown BigInt operation " + value_290
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_292)
                _stmt_stack[-1].append(value_293)
                _roots.operands[0].append(value_293)
                return value_293
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1 = False
def fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1(state, local_t2p_l2090_40d09093cb_0, local_t2p_l2091_43a546c83e_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1"
    global _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1 = True
    with state._heap.frame(state, (local_t2p_l2090_40d09093cb_0, local_t2p_l2091_43a546c83e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2090_40d09093cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2092_76ee652a21_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2092_76ee652a21_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2091_43a546c83e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13)
                local_t2p_l2093_ff2a4a20bf_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2093_ff2a4a20bf_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l2093_ff2a4a20bf_14
                    value_20 = local_t2p_l2092_76ee652a21_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 >= value_24
                    value_18 = value_25
                if value_18:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_26 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_26 = 0.0 / 0.0
                        value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        state._heap.poll()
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
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2092_76ee652a21_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2093_ff2a4a20bf_14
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
                value_35 = value_34
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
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

_linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d = False
def fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d(state, local_t2p_l2121_c76f1d3870_0, local_t2p_l2122_6c96736bc2_1):
    "Generated function: fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d"
    global _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d = True
    with state._heap.frame(state, (local_t2p_l2121_c76f1d3870_0, local_t2p_l2122_6c96736bc2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2121_c76f1d3870_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("startsWith")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2123_8a9aa65f75_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2123_8a9aa65f75_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2122_6c96736bc2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("startsWith")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, value_13, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2122_6c96736bc2_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2124_0126ad29f4_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2124_0126ad29f4_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2122_6c96736bc2_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2123_8a9aa65f75_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_27, value_28, value_34)
                local_t2p_l2125_8e365ce96a_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l2123_8a9aa65f75_7
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2124_0126ad29f4_19
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l2125_8e365ce96a_35
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_38, value_40, value_42)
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

_linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c = False
def fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c(state, local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1):
    "Generated function: fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c"
    global _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c = True
    with state._heap.frame(state, (local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2184_9f42a4bd69_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2185_58c475bb7c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("padEnd")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e = False
def fn_t2p_rt_core_ts_lowerOf_186610____462a37894e(state, local_t2p_l2339_171167be62_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_lowerOf_186610____462a37894e"
    global _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_lowerOf_186610____462a37894e = True
    with state._heap.frame(state, (local_t2p_l2339_171167be62_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2339_171167be62_0.get()
                value_3 = value_2 < 128.0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l2339_171167be62_0.get()
                        value_5 = value_4 >= 65.0
                        value_6 = value_5
                        if value_5:
                            value_7 = local_t2p_l2339_171167be62_0.get()
                            value_8 = value_7 <= 90.0
                            value_6 = value_8
                        if value_6:
                            value_10 = local_t2p_l2339_171167be62_0.get()
                            value_11 = value_10 + 32.0
                            value_9 = value_11
                        else:
                            value_12 = local_t2p_l2339_171167be62_0.get()
                            value_9 = value_12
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2339_171167be62_0.get()
                value_14 = value_13 < 256.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2339_171167be62_0.get()
                        value_16 = value_15 >= 192.0
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l2339_171167be62_0.get()
                            value_19 = value_18 <= 222.0
                            value_17 = value_19
                        value_20 = value_17
                        if value_17:
                            value_21 = local_t2p_l2339_171167be62_0.get()
                            value_22 = value_21 != 215.0
                            value_20 = value_22
                        if value_20:
                            value_24 = local_t2p_l2339_171167be62_0.get()
                            value_25 = value_24 + 32.0
                            value_23 = value_25
                        else:
                            value_26 = local_t2p_l2339_171167be62_0.get()
                            value_23 = value_26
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2339_171167be62_0.get()
                value_28 = value_27 < 384.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2339_171167be62_0.get()
                        value_30 = value_29 == 304.0
                        if value_30:
                            try:
                                value_31 = -(1.0)
                                return value_31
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
                        value_32 = local_t2p_l2339_171167be62_0.get()
                        value_33 = value_32 == 376.0
                        if value_33:
                            try:
                                return 255.0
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
                        value_34 = local_t2p_l2339_171167be62_0.get()
                        value_35 = value_34 >= 256.0
                        value_36 = value_35
                        if value_35:
                            value_37 = local_t2p_l2339_171167be62_0.get()
                            value_38 = value_37 <= 311.0
                            value_36 = value_38
                        value_39 = value_36
                        if not value_36:
                            value_40 = local_t2p_l2339_171167be62_0.get()
                            value_41 = value_40 >= 330.0
                            value_42 = value_41
                            if value_41:
                                value_43 = local_t2p_l2339_171167be62_0.get()
                                value_44 = value_43 <= 375.0
                                value_42 = value_44
                            value_39 = value_42
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l2339_171167be62_0.get()
                                if 2.0 == 0.0:
                                    value_46 = float('nan')
                                else:
                                    try:
                                        value_46 = math.fmod(value_45, 2.0)
                                    except ValueError:
                                        value_46 = float('nan')
                                value_47 = value_46 == 0.0
                                if value_47:
                                    value_49 = local_t2p_l2339_171167be62_0.get()
                                    value_50 = value_49 + 1.0
                                    value_48 = value_50
                                else:
                                    value_51 = local_t2p_l2339_171167be62_0.get()
                                    value_48 = value_51
                                return value_48
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l2339_171167be62_0.get()
                        value_53 = value_52 >= 313.0
                        value_54 = value_53
                        if value_53:
                            value_55 = local_t2p_l2339_171167be62_0.get()
                            value_56 = value_55 <= 328.0
                            value_54 = value_56
                        value_57 = value_54
                        if not value_54:
                            value_58 = local_t2p_l2339_171167be62_0.get()
                            value_59 = value_58 >= 377.0
                            value_60 = value_59
                            if value_59:
                                value_61 = local_t2p_l2339_171167be62_0.get()
                                value_62 = value_61 <= 382.0
                                value_60 = value_62
                            value_57 = value_60
                        if value_57:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l2339_171167be62_0.get()
                                if 2.0 == 0.0:
                                    value_64 = float('nan')
                                else:
                                    try:
                                        value_64 = math.fmod(value_63, 2.0)
                                    except ValueError:
                                        value_64 = float('nan')
                                value_65 = value_64 == 1.0
                                if value_65:
                                    value_67 = local_t2p_l2339_171167be62_0.get()
                                    value_68 = value_67 + 1.0
                                    value_66 = value_68
                                else:
                                    value_69 = local_t2p_l2339_171167be62_0.get()
                                    value_66 = value_69
                                return value_66
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l2339_171167be62_0.get()
                        return value_70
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
                value_71 = local_t2p_l2339_171167be62_0.get()
                value_72 = value_71 >= 902.0
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l2339_171167be62_0.get()
                    value_75 = value_74 <= 974.0
                    value_73 = value_75
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l2339_171167be62_0.get()
                        value_77 = value_76 >= 913.0
                        value_78 = value_77
                        if value_77:
                            value_79 = local_t2p_l2339_171167be62_0.get()
                            value_80 = value_79 <= 937.0
                            value_78 = value_80
                        value_81 = value_78
                        if value_78:
                            value_82 = local_t2p_l2339_171167be62_0.get()
                            value_83 = value_82 != 930.0
                            value_81 = value_83
                        if value_81:
                            try:
                                value_84 = local_t2p_l2339_171167be62_0.get()
                                value_85 = value_84 + 32.0
                                return value_85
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
                        value_86 = local_t2p_l2339_171167be62_0.get()
                        value_87 = value_86 == 902.0
                        if value_87:
                            try:
                                return 940.0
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
                        value_88 = local_t2p_l2339_171167be62_0.get()
                        value_89 = value_88 >= 904.0
                        value_90 = value_89
                        if value_89:
                            value_91 = local_t2p_l2339_171167be62_0.get()
                            value_92 = value_91 <= 906.0
                            value_90 = value_92
                        if value_90:
                            try:
                                value_93 = local_t2p_l2339_171167be62_0.get()
                                value_94 = value_93 + 37.0
                                return value_94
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
                        value_95 = local_t2p_l2339_171167be62_0.get()
                        value_96 = value_95 == 908.0
                        if value_96:
                            try:
                                return 972.0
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
                        value_97 = local_t2p_l2339_171167be62_0.get()
                        value_98 = value_97 == 910.0
                        value_99 = value_98
                        if not value_98:
                            value_100 = local_t2p_l2339_171167be62_0.get()
                            value_101 = value_100 == 911.0
                            value_99 = value_101
                        if value_99:
                            try:
                                value_102 = local_t2p_l2339_171167be62_0.get()
                                value_103 = value_102 + 63.0
                                return value_103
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
                        value_104 = local_t2p_l2339_171167be62_0.get()
                        value_105 = value_104 == 938.0
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l2339_171167be62_0.get()
                            value_108 = value_107 == 939.0
                            value_106 = value_108
                        if value_106:
                            try:
                                value_109 = local_t2p_l2339_171167be62_0.get()
                                value_110 = value_109 + 32.0
                                return value_110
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
                        value_111 = local_t2p_l2339_171167be62_0.get()
                        return value_111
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
                value_112 = local_t2p_l2339_171167be62_0.get()
                value_113 = value_112 >= 1024.0
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l2339_171167be62_0.get()
                    value_116 = value_115 <= 1327.0
                    value_114 = value_116
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l2339_171167be62_0.get()
                        value_118 = value_117 >= 1040.0
                        value_119 = value_118
                        if value_118:
                            value_120 = local_t2p_l2339_171167be62_0.get()
                            value_121 = value_120 <= 1071.0
                            value_119 = value_121
                        if value_119:
                            try:
                                value_122 = local_t2p_l2339_171167be62_0.get()
                                value_123 = value_122 + 32.0
                                return value_123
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
                        value_124 = local_t2p_l2339_171167be62_0.get()
                        value_125 = value_124 >= 1024.0
                        value_126 = value_125
                        if value_125:
                            value_127 = local_t2p_l2339_171167be62_0.get()
                            value_128 = value_127 <= 1039.0
                            value_126 = value_128
                        if value_126:
                            try:
                                value_129 = local_t2p_l2339_171167be62_0.get()
                                value_130 = value_129 + 80.0
                                return value_130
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
                        value_131 = local_t2p_l2339_171167be62_0.get()
                        value_132 = value_131 == 1216.0
                        if value_132:
                            try:
                                return 1231.0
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
                        value_133 = local_t2p_l2339_171167be62_0.get()
                        value_134 = value_133 >= 1120.0
                        value_135 = value_134
                        if value_134:
                            value_136 = local_t2p_l2339_171167be62_0.get()
                            value_137 = value_136 <= 1153.0
                            value_135 = value_137
                        value_138 = value_135
                        if not value_135:
                            value_139 = local_t2p_l2339_171167be62_0.get()
                            value_140 = value_139 >= 1162.0
                            value_141 = value_140
                            if value_140:
                                value_142 = local_t2p_l2339_171167be62_0.get()
                                value_143 = value_142 <= 1215.0
                                value_141 = value_143
                            value_138 = value_141
                        value_144 = value_138
                        if not value_138:
                            value_145 = local_t2p_l2339_171167be62_0.get()
                            value_146 = value_145 >= 1232.0
                            value_147 = value_146
                            if value_146:
                                value_148 = local_t2p_l2339_171167be62_0.get()
                                value_149 = value_148 <= 1327.0
                                value_147 = value_149
                            value_144 = value_147
                        if value_144:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l2339_171167be62_0.get()
                                if 2.0 == 0.0:
                                    value_151 = float('nan')
                                else:
                                    try:
                                        value_151 = math.fmod(value_150, 2.0)
                                    except ValueError:
                                        value_151 = float('nan')
                                value_152 = value_151 == 0.0
                                if value_152:
                                    value_154 = local_t2p_l2339_171167be62_0.get()
                                    value_155 = value_154 + 1.0
                                    value_153 = value_155
                                else:
                                    value_156 = local_t2p_l2339_171167be62_0.get()
                                    value_153 = value_156
                                return value_153
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_157 = local_t2p_l2339_171167be62_0.get()
                        value_158 = value_157 >= 1217.0
                        value_159 = value_158
                        if value_158:
                            value_160 = local_t2p_l2339_171167be62_0.get()
                            value_161 = value_160 <= 1230.0
                            value_159 = value_161
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_162 = local_t2p_l2339_171167be62_0.get()
                                if 2.0 == 0.0:
                                    value_163 = float('nan')
                                else:
                                    try:
                                        value_163 = math.fmod(value_162, 2.0)
                                    except ValueError:
                                        value_163 = float('nan')
                                value_164 = value_163 == 1.0
                                if value_164:
                                    value_166 = local_t2p_l2339_171167be62_0.get()
                                    value_167 = value_166 + 1.0
                                    value_165 = value_167
                                else:
                                    value_168 = local_t2p_l2339_171167be62_0.get()
                                    value_165 = value_168
                                return value_165
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_169 = local_t2p_l2339_171167be62_0.get()
                        return value_169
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
                value_170 = local_t2p_l2339_171167be62_0.get()
                value_171 = value_170 >= 65313.0
                value_172 = value_171
                if value_171:
                    value_173 = local_t2p_l2339_171167be62_0.get()
                    value_174 = value_173 <= 65338.0
                    value_172 = value_174
                if value_172:
                    try:
                        value_175 = local_t2p_l2339_171167be62_0.get()
                        value_176 = value_175 + 32.0
                        return value_176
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
                value_177 = local_t2p_l2339_171167be62_0.get()
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_caseNotYet_183854____64df867a63(state, value_178)
                if value_179:
                    value_181 = -(1.0)
                    value_180 = value_181
                else:
                    value_182 = local_t2p_l2339_171167be62_0.get()
                    value_180 = value_182
                return value_180
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33 = False
def fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33(state, local_t2p_l2580_19b44a1460_0, local_t2p_l2581_f154437e68_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33"
    global _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33 = True
    with state._heap.frame(state, (local_t2p_l2580_19b44a1460_0, local_t2p_l2581_f154437e68_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2580_19b44a1460_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2582_efe31122bf_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2581_f154437e68_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2583_dabd083a48_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2583_dabd083a48_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2583_dabd083a48_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2581_f154437e68_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2584_b154e8de5a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2584_b154e8de5a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2585_fc2b3daa9a_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2585_fc2b3daa9a_21
                            value_24 = local_t2p_l2582_efe31122bf_6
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
                                value_27 = local_t2p_l2583_dabd083a48_11
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l2584_b154e8de5a_20
                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l2580_19b44a1460_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l2585_fc2b3daa9a_21
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l2585_fc2b3daa9a_21
                                        value_41 = value_40
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        state._heap.poll()
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l2580_19b44a1460_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _roots.keep(_Vector([value_39, value_43, value_46], 3))
                                        local_t2p_l2586_cf1c9b0c7a_47 = _roots.bind(_Cell(value_47))
                                    value_49 = _roots.keep(local_t2p_l2586_cf1c9b0c7a_47)
                                    value_50 = value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_32, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53)
                                if value_54:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l2585_fc2b3daa9a_21
                                        value_56 = value_55
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                        _stmt_stack[-1].append(value_57)
                                        state._heap.poll()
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
                                value_58 = local_t2p_l2585_fc2b3daa9a_21
                                value_59 = value_58 + 1.0
                                local_t2p_l2585_fc2b3daa9a_21 = value_59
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
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2 = False
def fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, local_t2p_l2930_23167ebdff_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2"
    global _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2 = True
    with state._heap.frame(state, (local_t2p_l2930_23167ebdff_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2930_23167ebdff_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l2930_23167ebdff_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_722c8d56560652(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_8 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_722c8d56560652(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_722c8d56560652(value_7, value_9)
                    value_11 = value_10
                    if not value_10:
                        value_12 = local_t2p_l2930_23167ebdff_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._equal_722c8d56560652(value_13, value_15)
                        value_11 = value_16
                    value_17 = value_11
                    if not value_11:
                        value_18 = local_t2p_l2930_23167ebdff_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._equal_722c8d56560652(value_19, value_21)
                        value_17 = value_22
                    value_23 = value_17
                    if not value_17:
                        value_24 = local_t2p_l2930_23167ebdff_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._equal_722c8d56560652(value_25, value_27)
                        value_23 = value_28
                    value_5 = value_23
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: this builtin constructor needs its original allocation protocol")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                        _stmt_stack[-1].append(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l2930_23167ebdff_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_33)
                if value_34:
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
                value_35 = local_t2p_l2930_23167ebdff_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._read_tag_722c8d56560652(value_35, _roots.operands[-1])
                value_37 = value_36 != 7
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l2930_23167ebdff_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_40)
                        value_42 = value_41 + " is not a constructor"
                        value_43 = "" + value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
                        _stmt_stack[-1].append(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l2930_23167ebdff_0.get()
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                value_50 = _storage._copy_bd2038ed2e069f(value_49, False)
                local_t2p_l2931_cfb537b207_50 = value_50
                _roots.scopes[-1].append(local_t2p_l2931_cfb537b207_50)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2932_cf62b6983c_51 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2931_cfb537b207_50
                value_54 = _storage._read_tag_bd2038ed2e069f(value_53, _roots.operands[-1])
                value_55 = value_54 == 5
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2931_cfb537b207_50
                        if value_56.tag != 5:
                            raise PortableFault(1, None)
                        value_57 = value_56._read(3)
                        value_58 = value_57 == ""
                        value_59 = value_58
                        if not value_58:
                            value_60 = local_t2p_l2931_cfb537b207_50
                            if value_60.tag != 5:
                                raise PortableFault(1, None)
                            value_61 = value_60._read(3)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_62)
                            value_64 = value_63 > 100.0
                            value_59 = value_64
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_65 = _Cell("t2p: constructor diagnostics need original callable runtime text")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_65)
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
                        value_67 = local_t2p_l2931_cfb537b207_50
                        if value_67.tag != 5:
                            raise PortableFault(1, None)
                        value_68 = value_67._read(3)
                        local_t2p_l2932_cf62b6983c_51 = value_68
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l2931_cfb537b207_50
                        value_70 = _storage._read_tag_bd2038ed2e069f(value_69, _roots.operands[-1])
                        value_71 = value_70 == 9
                        if value_71:
                            try:
                                value_72 = local_t2p_l2931_cfb537b207_50
                                if value_72.tag != 9:
                                    raise PortableFault(1, None)
                                value_73 = value_72._read(0)
                                value_74 = value_73 + "() { [native code] }"
                                value_75 = "function " + value_74
                                local_t2p_l2932_cf62b6983c_51 = value_75
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l2931_cfb537b207_50
                                value_77 = _storage._read_tag_bd2038ed2e069f(value_76, _roots.operands[-1])
                                value_78 = value_77 == 3
                                if value_78:
                                    try:
                                        local_t2p_l2932_cf62b6983c_51 = "[object Array]"
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l2931_cfb537b207_50
                                        value_80 = _storage._read_tag_bd2038ed2e069f(value_79, _roots.operands[-1])
                                        value_81 = value_80 == 0
                                        value_82 = value_81
                                        if value_81:
                                            value_83 = local_t2p_l2930_23167ebdff_0.get()
                                            _stmt_stack[-1].append(value_83)
                                            if value_83.tag != 7:
                                                raise PortableFault(1, None)
                                            value_84 = value_83._read(0)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_87, value_91)
                                            value_82 = value_92
                                        if value_82:
                                            def value_93():
                                                nonlocal local_t2p_l2932_cf62b6983c_51
                                                try:
                                                    local_t2p_l2932_cf62b6983c_51 = "#<Object>"
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_93()
                                        else:
                                            def value_94():
                                                nonlocal local_t2p_l2932_cf62b6983c_51
                                                with _roots.heap.statement_context:
                                                    value_95 = _Cell("t2p: constructor diagnostics need original side-effect-free object inspection")
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_94()
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l2932_cf62b6983c_51
                value_98 = value_97 + " is not a constructor"
                value_99 = "" + value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a = False
def fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a(state, local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1):
    "Generated function: fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a"
    global _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a = True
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
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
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
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2935_618f3a027c_6
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 < 3.0
                if value_21:
                    value_23 = local_t2p_l2935_618f3a027c_6
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l2934_7e0236214c_1.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(2.0)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_22 = value_28
                local_t2p_l2936_ce54a83376_28 = value_22
                _roots.scopes[-1].append(local_t2p_l2936_ce54a83376_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_34 >= 3.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2936_ce54a83376_28
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = fn_t2p_rt_core_ts_reflectConstructorCheck_2_a338d8b4f2(state, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("Reflect.construct")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l2937_830ad60c4b_46 = value_46
                _roots.scopes[-1].append(local_t2p_l2937_830ad60c4b_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l2935_618f3a027c_6
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2937_830ad60c4b_46
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2936_ce54a83376_28
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_50, value_52, value_55)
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

_linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903 = False
def fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903(state, local_t2p_l2990_f665050296_0, local_t2p_l2991_8388de3926_1):
    "Generated function: fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903"
    global _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903 = True
    with state._heap.frame(state, (local_t2p_l2990_f665050296_0, local_t2p_l2991_8388de3926_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2991_8388de3926_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2992_3109e5909f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2992_3109e5909f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2992_3109e5909f_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.has called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                value_13 = local_t2p_l2992_3109e5909f_6
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2991_8388de3926_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_15, value_22)
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                _stmt_stack[-1].append(value_25)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a = False
def fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a(state, local_t2p_l3150_e6c8b2b259_0):
    "Generated function: fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a"
    global _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a, unit_232313f05355, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a = True
    with state._heap.frame(state, (local_t2p_l3150_e6c8b2b259_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3150_e6c8b2b259_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3151_dfbaa1d4ad_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3151_dfbaa1d4ad_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3151_dfbaa1d4ad_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                local_t2p_l3152_f7d00e373d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3152_f7d00e373d_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l3151_dfbaa1d4ad_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                local_t2p_l3153_374439c096_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3153_374439c096_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3153_374439c096_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3154_7cdae9ef5a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3154_7cdae9ef5a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3154_7cdae9ef5a_22
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_27)
                        state._heap.poll()
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        with _roots.heap.scope_context:
                            try:
                                value_29 = local_t2p_l3152_f7d00e373d_11
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                value_31 = _Cell(value_30)
                                value_32 = _Vector([value_31], 1)
                                local_t2p_l3155_6f830824e2_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l3155_6f830824e2_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_28, value_36)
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
                value_38 = local_t2p_l3154_7cdae9ef5a_22
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3153_374439c096_16
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        value_44 = local_t2p_l3152_f7d00e373d_11
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        value_46 = _Cell(value_45)
                        value_47 = _Vector([value_46], 1)
                        local_t2p_l3156_e573643a58_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l3156_e573643a58_47)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_43, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l3157_c341b06b76_52 = value_52
                _roots.scopes[-1].append(local_t2p_l3157_c341b06b76_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l3157_c341b06b76_52
                value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                value_56 = value_55 != 7
                value_57 = value_56
                if value_56:
                    value_58 = local_t2p_l3157_c341b06b76_52
                    value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                    value_60 = value_59 != 1
                    value_57 = value_60
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("'getPrototypeOf' on proxy: trap returned neither object nor null")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_61)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l3152_f7d00e373d_11
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_65)
                value_67 = not (value_66)
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l3157_c341b06b76_52
                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_72)
                    state._heap.poll()
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        try:
                            value_74 = local_t2p_l3152_f7d00e373d_11
                            value_75 = _storage._copy_722c8d56560652(value_74, False)
                            value_76 = _Cell(value_75)
                            value_77 = _Vector([value_76], 1)
                            local_t2p_l3158_8691571d4f_77 = _roots.bind(_Cell(value_77))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = _roots.keep(local_t2p_l3158_8691571d4f_77)
                        value_80 = value_79
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_73, value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_71, value_83)
                    value_85 = not (value_84)
                    value_68 = value_85
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_86 = _Cell("'getPrototypeOf' on proxy: proxy target is non-extensible but the trap did not return its actual prototype")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        _roots.operands[0].append(value_87)
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l3157_c341b06b76_52
                value_89 = _storage._copy_722c8d56560652(value_88, False)
                _roots.operands[0].append(value_89)
                return value_89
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

_linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573 = False
def fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573(state, local_t2p_l3168_2214c4ec3c_0, local_t2p_l3169_a3689205f2_1, local_t2p_l3170_ad4b4d301a_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573"
    global _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573 = True
    with state._heap.frame(state, (local_t2p_l3168_2214c4ec3c_0, local_t2p_l3169_a3689205f2_1, local_t2p_l3170_ad4b4d301a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3168_2214c4ec3c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("deleteProperty")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3171_a9d1554442_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3171_a9d1554442_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3171_a9d1554442_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3172_7fe50d621f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3172_7fe50d621f_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3171_a9d1554442_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                local_t2p_l3173_821a3e4d8e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3173_821a3e4d8e_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3173_821a3e4d8e_18
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("deleteProperty")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3174_247a6b1ad1_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3174_247a6b1ad1_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3174_247a6b1ad1_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l3172_7fe50d621f_13
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3169_a3689205f2_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l3170_ad4b4d301a_2.get()
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_31, value_34, value_36)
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
                value_38 = local_t2p_l3174_247a6b1ad1_24
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3173_821a3e4d8e_18
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        value_44 = local_t2p_l3172_7fe50d621f_13
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        value_46 = _Cell(value_45)
                        value_47 = local_t2p_l3169_a3689205f2_1.get()
                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_46, value_49], 2)
                        local_t2p_l3175_ddd25f9eec_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l3175_ddd25f9eec_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_43, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56)
                value_58 = not (value_57)
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l3170_ad4b4d301a_2.get()
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l3169_a3689205f2_1.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _storage._copy_722c8d56560652(value_60, False)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_62)
                                value_64 = "'deleteProperty' on proxy: trap returned falsish for property '" + value_63
                                value_65 = value_64 + "'"
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_66)
                                _stmt_stack[-1].append(value_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_68)
                state._heap.poll()
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    try:
                        value_70 = local_t2p_l3172_7fe50d621f_13
                        value_71 = _storage._copy_722c8d56560652(value_70, False)
                        value_72 = _Cell(value_71)
                        value_73 = local_t2p_l3169_a3689205f2_1.get()
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        value_75 = _Cell(value_74)
                        value_76 = _Vector([value_72, value_75], 2)
                        local_t2p_l3176_6234fea182_76 = _roots.bind(_Cell(value_76))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l3176_6234fea182_76)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_69, value_80)
                _stmt_stack[-1].append(value_81)
                local_t2p_l3177_c1217855ad_81 = value_81
                _roots.scopes[-1].append(local_t2p_l3177_c1217855ad_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l3177_c1217855ad_81
                value_84 = _storage._read_tag_722c8d56560652(value_83, _roots.operands[-1])
                value_85 = value_84 == 0
                if value_85:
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
                value_86 = local_t2p_l3177_c1217855ad_81
                value_87 = _storage._copy_722c8d56560652(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("configurable")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91)
                value_93 = not (value_92)
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l3169_a3689205f2_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_96)
                        value_98 = "'deleteProperty' on proxy: trap returned truish for property '" + value_97
                        value_99 = value_98 + "' which is non-configurable in the proxy target"
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100)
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
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l3172_7fe50d621f_13
                value_103 = _storage._copy_722c8d56560652(value_102, False)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_104)
                value_106 = not (value_105)
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l3169_a3689205f2_1.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _storage._copy_722c8d56560652(value_107, False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_109)
                        value_111 = "'deleteProperty' on proxy: trap returned truish for property '" + value_110
                        value_112 = value_111 + "' but the proxy target is non-extensible"
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_113)
                        _stmt_stack[-1].append(value_114)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641 = False
def fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state):
    "Generated function: fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641"
    global _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l3195_833c4616c9_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l3195_833c4616c9_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l3195_833c4616c9_4
                            value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                            value_8 = value_7 == 7
                            if value_8:
                                try:
                                    value_9 = None
                                    try:
                                        value_11 = local_t2p_l3195_833c4616c9_4
                                        if value_11.tag != 7:
                                            raise PortableFault(1, None)
                                        value_12 = value_11._read(0)
                                        if value_12 is None:
                                            raise PortableFault(1, None)
                                        value_13 = value_12.get()
                                        value_10 = value_13
                                    except PortableFault as value_14:
                                        value_9 = value_14
                                        value_10 = None
                                    if value_9 is not None:
                                        raise value_9
                                    value_10._cell(8).value = "Reflect"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l3195_833c4616c9_4
                                    if value_15.tag != 7:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = "Reflect"
                                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                    _stmt_stack[-1].append(value_22)
                                    state._heap.poll()
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(True)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_17, value_20, value_23, value_24, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l3195_833c4616c9_4
                                    if value_28.tag != 7:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("construct")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("construct")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_33)
                                    def value_34():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_34()
                                        return _Function(fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a, invoke, clone, state._function_code(fn_t2p_rt_core_ts_reflectConstruct_237798___2d1c5c4f4a), (state, ))
                                    value_35 = _roots.keep(value_34())
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_32, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(True)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, value_31, value_38, value_39, value_40, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l3195_833c4616c9_4
                                    if value_43.tag != 7:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("get")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("get")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_48)
                                    def value_49():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_49()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectGet_132981____65899318ce), (state, ))
                                    value_50 = _roots.keep(value_49())
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_47, value_48, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(True)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(True)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, value_46, value_53, value_54, value_55, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l3195_833c4616c9_4
                                    if value_58.tag != 7:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("set")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("set")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_63)
                                    def value_64():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_64()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectSet_244675____d24737f4eb), (state, ))
                                    value_65 = _roots.keep(value_64())
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_62, value_63, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(False)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_60, value_61, value_68, value_69, value_70, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l3195_833c4616c9_4
                                    if value_73.tag != 7:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("has")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("has")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903, invoke, clone, state._function_code(fn_t2p_rt_core_ts_reflectHas_244991____0997dcc903), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_77, value_78, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_75, value_76, value_83, value_84, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l3195_833c4616c9_4
                                    if value_88.tag != 7:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._read(0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("apply")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("apply")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_93)
                                    def value_94():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_94()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231), (state, ))
                                    value_95 = _roots.keep(value_94())
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_92, value_93, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(False)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(True)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(True)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_90, value_91, value_98, value_99, value_100, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l3195_833c4616c9_4
                                    if value_103.tag != 7:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._read(0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_108)
                                    def value_109():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_109()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDescriptor_245786__6bebad15de), (state, ))
                                    value_110 = _roots.keep(value_109())
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_107, value_108, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(True)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_105, value_106, value_113, value_114, value_115, value_116)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l3195_833c4616c9_4
                                    if value_118.tag != 7:
                                        raise PortableFault(1, None)
                                    value_119 = value_118._read(0)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_123)
                                    def value_124():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_124()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5), (state, ))
                                    value_125 = _roots.keep(value_124())
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_122, value_123, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(True)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_120, value_121, value_128, value_129, value_130, value_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l3195_833c4616c9_4
                                    if value_133.tag != 7:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_138)
                                    def value_139():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_137, value_138, value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(True)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(True)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_135, value_136, value_143, value_144, value_145, value_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l3195_833c4616c9_4
                                    if value_148.tag != 7:
                                        raise PortableFault(1, None)
                                    value_149 = value_148._read(0)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_153)
                                    def value_154():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_154()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f), (state, ))
                                    value_155 = _roots.keep(value_154())
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_152, value_153, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(False)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(True)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(True)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_150, value_151, value_158, value_159, value_160, value_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l3195_833c4616c9_4
                                    if value_163.tag != 7:
                                        raise PortableFault(1, None)
                                    value_164 = value_163._read(0)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_168)
                                    def value_169():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_169()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326), (state, ))
                                    value_170 = _roots.keep(value_169())
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_167, value_168, value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(False)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(True)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(True)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_165, value_166, value_173, value_174, value_175, value_176)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_178 = local_t2p_l3195_833c4616c9_4
                                    if value_178.tag != 7:
                                        raise PortableFault(1, None)
                                    value_179 = value_178._read(0)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_183)
                                    def value_184():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_184()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744), (state, ))
                                    value_185 = _roots.keep(value_184())
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_182, value_183, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(False)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(True)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(True)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_180, value_181, value_188, value_189, value_190, value_191)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_193 = local_t2p_l3195_833c4616c9_4
                                    if value_193.tag != 7:
                                        raise PortableFault(1, None)
                                    value_194 = value_193._read(0)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_198)
                                    def value_199():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_199()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb), (state, ))
                                    value_200 = _roots.keep(value_199())
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_197, value_198, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(False)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(True)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(True)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_195, value_196, value_203, value_204, value_205, value_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l3195_833c4616c9_4
                                    if value_208.tag != 7:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_213)
                                    def value_214():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_214()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037), (state, ))
                                    value_215 = _roots.keep(value_214())
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_212, value_213, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(False)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(True)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(True)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_210, value_211, value_218, value_219, value_220, value_221)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_223 = local_t2p_l3195_833c4616c9_4
                                    if value_223.tag != 7:
                                        raise PortableFault(1, None)
                                    value_224 = value_223._read(0)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell("Reflect")
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_225, value_226)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_228 = local_t2p_l3195_833c4616c9_4
                            value_229 = _storage._copy_722c8d56560652(value_228, False)
                            state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.value, value_229)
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
                value_230 = state.global_t2p_rt_core_ts_reflectGlobalCache_238370_73a25973cf.get()
                value_231 = _storage._copy_722c8d56560652(value_230, False)
                _roots.operands[0].append(value_231)
                return value_231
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

_linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34 = False
def fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("map")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775 = False
def fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("repeat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267 = False
def fn_t2p_rt_core_ts_t2p_top_275471____352626e267(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275471____352626e267"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275471____352626e267 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("localeCompare")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342 = False
def fn_t2p_rt_core_ts_t2p_top_275534____87e064a342(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275534____87e064a342"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275534____87e064a342 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("normalize")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringNormalize_182551____401e078ecc), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96 = False
def fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toLocaleUpperCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c = False
def fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, local_t2p_l3274_746213927d_0, local_t2p_l3275_c15127d773_1):
    "Generated function: fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c"
    global _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c = True
    with state._heap.frame(state, (local_t2p_l3274_746213927d_0, local_t2p_l3275_c15127d773_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3275_c15127d773_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3274_746213927d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l3276_4568ea5a5a_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3276_4568ea5a5a_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3277_bf08cdcc57_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3277_bf08cdcc57_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3277_bf08cdcc57_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 != 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Result of the Symbol.iterator method is not an object")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3277_bf08cdcc57_14
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3277_bf08cdcc57_14
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("next")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        state._heap.poll()
                        value_29 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(value_22, value_27, value_28, False))
                        local_t2p_l3278_16953aae1f_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l3278_16953aae1f_29)
                    value_32 = value_31
                local_t2p_l3279_c11c739f4f_32 = value_32
                _roots.scopes[-1].append(local_t2p_l3279_c11c739f4f_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_34)
                state._heap.poll()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3279_c11c739f4f_32
                value_37 = value_36
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_35, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_41)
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

_linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7 = False
def fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, local_t2p_l3286_ba44afa505_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7"
    global _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7 = True
    with state._heap.frame(state, (local_t2p_l3286_ba44afa505_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3286_ba44afa505_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3286_ba44afa505_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l3287_9701f60321_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3287_9701f60321_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3287_9701f60321_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 26
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l3287_9701f60321_9
                                if value_15.tag != 26:
                                    raise PortableFault(1, None)
                                value_16 = value_15._read(0)
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                                value_19 = not (value_18)
                                value_14 = value_19
                            if value_14:
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = local_t2p_l3287_9701f60321_9
                                        if value_20.tag != 26:
                                            raise PortableFault(1, None)
                                        value_21 = value_20._read(0)
                                        local_t2p_l3288_8952e1f7b5_21 = value_21
                                        _roots.scopes[-1].append(local_t2p_l3288_8952e1f7b5_21)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_23 = None
                                        try:
                                            value_25 = local_t2p_l3288_8952e1f7b5_21
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_24 = value_26
                                        except PortableFault as value_27:
                                            value_23 = value_27
                                            value_24 = None
                                        if value_23 is not None:
                                            raise value_23
                                        value_24._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l3288_8952e1f7b5_21
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell("return")
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l3289_9e43a8427a_34 = value_34
                                        _roots.scopes[-1].append(local_t2p_l3289_9e43a8427a_34)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l3289_9e43a8427a_34
                                        value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                                        value_38 = value_37 == 0
                                        value_39 = value_38
                                        if not value_38:
                                            value_40 = local_t2p_l3289_9e43a8427a_34
                                            value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                            value_42 = value_41 == 1
                                            value_39 = value_42
                                        if value_39:
                                            def value_43():
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_43()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_44 = local_t2p_l3289_9e43a8427a_34
                                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l3288_8952e1f7b5_21
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        def value_52():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_53 = _Vector([], 0)
                                                    local_t2p_l3290_a0e75e4445_53 = _roots.bind(_Cell(value_53))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_55 = _roots.keep(local_t2p_l3290_a0e75e4445_53)
                                                value_56 = value_55
                                            return value_56
                                        value_57 = _roots.keep(value_52())
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_46, value_51, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        local_t2p_l3291_be3d168630_59 = _roots.bind(_Cell(value_59))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = local_t2p_l3291_be3d168630_59.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                                        value_63 = value_62 != 7
                                        if value_63:
                                            def value_64():
                                                with _roots.heap.statement_context:
                                                    value_65 = local_t2p_l3291_be3d168630_59.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_67)
                                                    value_69 = value_68 + " is not an object"
                                                    value_70 = "Iterator result " + value_69
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_71)
                                                    _stmt_stack[-1].append(value_72)
                                            value_64()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424 = False
def fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424(state, local_t2p_l3470_fcc3c1e2c8_0, local_t2p_l3471_cc85743ba9_1):
    "Generated function: fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424"
    global _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424 = True
    with state._heap.frame(state, (local_t2p_l3470_fcc3c1e2c8_0, local_t2p_l3471_cc85743ba9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3470_fcc3c1e2c8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l3470_fcc3c1e2c8_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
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
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3472_a9e5dc2c64_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3472_a9e5dc2c64_8)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_12 = local_t2p_l3470_fcc3c1e2c8_0.get()
                    if value_12.tag != 7:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_11 = value_14
                except PortableFault as value_15:
                    value_10 = value_15
                    value_11 = None
                value_16 = local_t2p_l3472_a9e5dc2c64_8
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_17,))
                if value_10 is not None:
                    raise value_10
                value_11._cell(6).value = _storage._store_bd2038ed2e069f(value_11._cell(6).value, value_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3470_fcc3c1e2c8_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3471_cc85743ba9_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, value_21, value_23, value_24)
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

_linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50 = False
def fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50(state, local_t2p_l3514_2caed95f5c_0, local_t2p_l3515_b4677c6b58_1):
    "Generated function: fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50"
    global _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_setForEach_312516____2ecc328a50 = True
    with state._heap.frame(state, (local_t2p_l3514_2caed95f5c_0, local_t2p_l3515_b4677c6b58_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3514_2caed95f5c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("forEach")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3516_e07b388e01_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3515_b4677c6b58_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3517_1f7079b303_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3517_1f7079b303_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3517_1f7079b303_12
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3515_b4677c6b58_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3518_28d777ea8c_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3518_28d777ea8c_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3519_dbdc835dd2_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l3519_dbdc835dd2_22
                            value_25 = local_t2p_l3516_e07b388e01_7.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l3516_e07b388e01_7.get()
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
                                value_38 = local_t2p_l3519_dbdc835dd2_22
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
                                        value_42 = local_t2p_l3517_1f7079b303_12
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l3518_28d777ea8c_21
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        def value_48():
                                            nonlocal local_t2p_l3519_dbdc835dd2_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_49 = local_t2p_l3516_e07b388e01_7.get()
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    value_53 = local_t2p_l3519_dbdc835dd2_22
                                                    value_54 = value_53
                                                    if math.isnan(value_54):
                                                        value_54 = 0
                                                    elif math.isinf(value_54):
                                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                    else:
                                                        value_54 = int(value_54)
                                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                                        raise PortableFault(1, None)
                                                    value_56 = value_52.cells[value_55].get()
                                                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                                                    value_58 = _Cell(value_57)
                                                    value_59 = local_t2p_l3516_e07b388e01_7.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l3519_dbdc835dd2_22
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                    value_68 = _Cell(value_67)
                                                    value_69 = local_t2p_l3514_2caed95f5c_0.get()
                                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                    value_71 = _Cell(value_70)
                                                    value_72 = _Vector([value_58, value_68, value_71], 3)
                                                    local_t2p_l3520_c02420ab6d_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l3520_c02420ab6d_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_48())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_47, value_77)
                                        _stmt_stack[-1].append(value_78)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l3519_dbdc835dd2_22
                                value_80 = value_79 + 1.0
                                local_t2p_l3519_dbdc835dd2_22 = value_80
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f = False
def fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f(state, local_t2p_l3665_f8ee80272b_0, local_t2p_l3666_d766a83b77_1):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f"
    global _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f = True
    with state._heap.frame(state, (local_t2p_l3665_f8ee80272b_0, local_t2p_l3666_d766a83b77_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3666_d766a83b77_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3667_cfeaf7a61b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3667_cfeaf7a61b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3666_d766a83b77_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3668_17c4249efd_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3668_17c4249efd_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3667_cfeaf7a61b_8
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3668_17c4249efd_15
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_19, value_22)
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                _stmt_stack[-1].append(value_25)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6 = False
def fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, local_t2p_l3682_8d0b11c933_0, local_t2p_l3683_b82c385235_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6"
    global _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6 = True
    with state._heap.frame(state, (local_t2p_l3682_8d0b11c933_0, local_t2p_l3683_b82c385235_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3683_b82c385235_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3684_4cc038cb64_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3684_4cc038cb64_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3684_4cc038cb64_8
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 == 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3684_4cc038cb64_8
                        if value_13.tag != 7:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_15)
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
                value_17 = local_t2p_l3684_4cc038cb64_8
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 4
                if value_19:
                    try:
                        value_20 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_21,))
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l3684_4cc038cb64_8
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 == 6
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_27)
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
            _stmt_stack.append([])
            try:
                value_29 = _Cell("t2p: primitive prototype boxing for this value is not translated yet")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                _stmt_stack[-1].append(value_30)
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

_linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3 = False
def fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, local_t2p_l3877_898598f1f3_0, local_t2p_l3878_0b55a940d4_1, local_t2p_l3879_8f0a91fd1c_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3"
    global _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3 = True
    with state._heap.frame(state, (local_t2p_l3877_898598f1f3_0, local_t2p_l3878_0b55a940d4_1, local_t2p_l3879_8f0a91fd1c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3877_898598f1f3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l3877_898598f1f3_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                    value_10 = value_9 != 1
                    value_7 = value_10
                if value_7:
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
                value_11 = local_t2p_l3877_898598f1f3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3878_0b55a940d4_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3879_8f0a91fd1c_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_13, value_16, value_18)
                _stmt_stack[-1].append(value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc = False
def fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, local_t2p_l3909_e2848e50b3_0, local_t2p_l3910_2e4c3c1aa8_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc"
    global _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc = True
    with state._heap.frame(state, (local_t2p_l3909_e2848e50b3_0, local_t2p_l3910_2e4c3c1aa8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3910_2e4c3c1aa8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l3909_e2848e50b3_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 7
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l3909_e2848e50b3_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11.tag != 7:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_bd2038ed2e069f(value_14, _roots.operands[-1])
                    value_16 = value_15 == 33
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3909_e2848e50b3_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3910_2e4c3c1aa8_1.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 3:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3909_e2848e50b3_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3909_e2848e50b3_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3910_2e4c3c1aa8_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476 = False
def fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476(state, local_t2p_l3923_2cd0086d05_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476"
    global _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476 = True
    with state._heap.frame(state, (local_t2p_l3923_2cd0086d05_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3923_2cd0086d05_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4)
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

_linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe = False
def fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe(state, local_t2p_l3925_0268c070cf_0, local_t2p_l3926_00f29244ab_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe"
    global _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe = True
    with state._heap.frame(state, (local_t2p_l3925_0268c070cf_0, local_t2p_l3926_00f29244ab_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3926_00f29244ab_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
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

_linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac = False
def fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac(state, local_t2p_l3927_6869456310_0, local_t2p_l3928_f2c62d2414_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac"
    global _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac = True
    with state._heap.frame(state, (local_t2p_l3927_6869456310_0, local_t2p_l3928_f2c62d2414_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3928_f2c62d2414_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3929_6d9f9ca0a4_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3929_6d9f9ca0a4_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3928_f2c62d2414_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3930_34f29d16fc_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3930_34f29d16fc_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3930_34f29d16fc_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3930_34f29d16fc_11
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l3929_6d9f9ca0a4_6
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 == 0
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l3929_6d9f9ca0a4_6
                    value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                    value_26 = value_25 == 1
                    value_23 = value_26
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3929_6d9f9ca0a4_6
                        value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                        value_29 = value_28 == 1
                        if value_29:
                            value_30 = "object null"
                        else:
                            value_30 = "undefined"
                        value_31 = value_30 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_32 = "" + value_31
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        raise _Return(value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l3929_6d9f9ca0a4_6
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("iterator")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l3931_2e3a9d03d5_41 = value_41
                _roots.scopes[-1].append(local_t2p_l3931_2e3a9d03d5_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l3931_2e3a9d03d5_41
                value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                value_45 = value_44 == 0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l3931_2e3a9d03d5_41
                    value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                    value_49 = value_48 == 1
                    value_46 = value_49
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l3929_6d9f9ca0a4_6
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l3930_34f29d16fc_11
                        value_54 = _storage._copy_722c8d56560652(value_53, False)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l3928_f2c62d2414_1.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(2.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a(state, value_52, value_55, value_60)
                        _stmt_stack[-1].append(value_61)
                        raise _Return(value_61)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l3931_2e3a9d03d5_41
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_64)
                value_66 = not (value_65)
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("%Array%.from requires that the property of the first argument, items[Symbol.iterator], when exists, be a function")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        raise _Return(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l3929_6d9f9ca0a4_6
                value_70 = _storage._copy_722c8d56560652(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l3931_2e3a9d03d5_41
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, value_71, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l3932_31638d19f0_75 = _roots.bind(_Cell(value_75))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_77 = _Vector([], 0)
                        local_t2p_l3933_d7cd87e460_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l3933_d7cd87e460_77)
                    value_80 = value_79
                local_t2p_l3934_bd57e07bac_80 = value_80
                _roots.scopes[-1].append(local_t2p_l3934_bd57e07bac_80)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3935_7af8072874_81 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_83 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l3932_31638d19f0_75.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _storage._copy_722c8d56560652(value_85, False)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(0.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_87, value_88)
                            local_t2p_l3936_d6ed3ddf58_89 = value_89
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_91 = local_t2p_l3936_d6ed3ddf58_89
                                    value_92 = value_91 >= 0.0
                                    value_93 = value_92
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_93:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_94 = local_t2p_l3932_31638d19f0_75.get()
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = local_t2p_l3936_d6ed3ddf58_89
                                            value_98 = _Cell(value_97)
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_96, value_98)
                                            _stmt_stack[-1].append(value_99)
                                            local_t2p_l3937_fe74bdac1e_99 = _roots.bind(_Cell(value_99))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_101 = local_t2p_l3934_bd57e07bac_80
                                            if value_101 is None:
                                                raise PortableFault(1, None)
                                            value_102 = value_101.get()
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = local_t2p_l3930_34f29d16fc_11
                                            value_104 = _storage._read_tag_722c8d56560652(value_103, _roots.operands[-1])
                                            value_105 = value_104 == 0
                                            if value_105:
                                                value_107 = local_t2p_l3937_fe74bdac1e_99.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _storage._copy_722c8d56560652(value_107, False)
                                                _stmt_stack[-1].append(value_108)
                                                value_106 = value_108
                                            else:
                                                value_109 = local_t2p_l3930_34f29d16fc_11
                                                value_110 = _storage._copy_722c8d56560652(value_109, False)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = local_t2p_l3928_f2c62d2414_1.get()
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(2.0)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_113, value_114)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                def value_117():
                                                    nonlocal local_t2p_l3935_7af8072874_81, local_t2p_l3936_d6ed3ddf58_89
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_118 = local_t2p_l3937_fe74bdac1e_99.get()
                                                            value_119 = _storage._copy_722c8d56560652(value_118, False)
                                                            value_120 = _Cell(value_119)
                                                            value_121 = local_t2p_l3935_7af8072874_81
                                                            value_122 = value_121
                                                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_122,))
                                                            value_124 = _Cell(value_123)
                                                            value_125 = _Vector([value_120, value_124], 2)
                                                            local_t2p_l3938_9577e71c25_125 = _roots.bind(_Cell(value_125))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_127 = _roots.keep(local_t2p_l3938_9577e71c25_125)
                                                        value_128 = value_127
                                                    return value_128
                                                value_129 = _roots.keep(value_117())
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_111, value_116, value_130)
                                                _stmt_stack[-1].append(value_131)
                                                value_106 = value_131
                                            value_132 = value_102.capacity
                                            try:
                                                value_102.cells.append(_Cell(value_106))
                                                value_133 = len(value_102.cells)
                                                value_102.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                                                if value_102.capacity != value_132:
                                                    value_102.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        try:
                                            value_134 = local_t2p_l3935_7af8072874_81
                                            value_135 = value_134 + 1.0
                                            local_t2p_l3935_7af8072874_81 = value_135
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_136 = local_t2p_l3932_31638d19f0_75.get()
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = _storage._copy_722c8d56560652(value_136, False)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = local_t2p_l3936_d6ed3ddf58_89
                                            value_140 = value_139 + 1.0
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_138, value_141)
                                            local_t2p_l3936_d6ed3ddf58_89 = value_142
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_84:
                        if value_84.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l3939_2bcc3ee631_142 = _roots.bind(_Cell(value_84.value))
                                _stmt_stack.append([])
                                try:
                                    value_144 = None
                                    try:
                                        try:
                                            def value_146():
                                                nonlocal local_t2p_l3935_7af8072874_81
                                                _stmt_stack.append([])
                                                try:
                                                    value_147 = local_t2p_l3932_31638d19f0_75.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = _storage._copy_722c8d56560652(value_147, False)
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = _Cell(value_148)
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_149)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_146()
                                        except _Thrown as value_145:
                                            if value_145.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3940_4743ed4159_150 = _roots.bind(_Cell(value_145.value))
                                            else:
                                                raise
                                    except BaseException as value_145:
                                        value_144 = value_145
                                    if not isinstance(value_144, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_144):
                                                pass
                                        except BaseException as value_145:
                                            value_144 = value_145
                                    if value_144 is not None:
                                        raise value_144
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l3939_2bcc3ee631_142.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _storage._copy_722c8d56560652(value_152, False)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_154)
                                    _stmt_stack[-1].append(value_155)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_84:
                    value_83 = value_84
                if not isinstance(value_83, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_83):
                            pass
                    except BaseException as value_84:
                        value_83 = value_84
                if value_83 is not None:
                    raise value_83
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l3934_bd57e07bac_80
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_157)
                _stmt_stack[-1].append(value_158)
                raise _Return(value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26 = False
def fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, local_t2p_l3956_267d56f0a1_0, local_t2p_l3957_33d20604dc_1):
    "Generated function: fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26"
    global _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26 = True
    with state._heap.frame(state, (local_t2p_l3956_267d56f0a1_0, local_t2p_l3957_33d20604dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3956_267d56f0a1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3956_267d56f0a1_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l3957_33d20604dc_1.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l3956_267d56f0a1_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                if value_14:
                    try:
                        value_15 = local_t2p_l3956_267d56f0a1_0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3956_267d56f0a1_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 4
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: a sloppy function called on a string needs its String exotic object")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_20)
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
                value_22 = local_t2p_l3956_267d56f0a1_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1(state, value_24)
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

_linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049 = False
def fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049(state, local_t2p_l3970_61cc114561_0, local_t2p_l3971_c2edeb8537_1):
    "Generated function: fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049"
    global _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049 = True
    with state._heap.frame(state, (local_t2p_l3970_61cc114561_0, local_t2p_l3971_c2edeb8537_1,)) as _roots:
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
                value_5 = local_t2p_l3971_c2edeb8537_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b = False
def fn_t2p_rt_core_ts_mathMax_381180____803eff434b(state, local_t2p_l4105_1cdad312a3_0, local_t2p_l4106_b6111ee578_1):
    "Generated function: fn_t2p_rt_core_ts_mathMax_381180____803eff434b"
    global _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathMax_381180____803eff434b = True
    with state._heap.frame(state, (local_t2p_l4105_1cdad312a3_0, local_t2p_l4106_b6111ee578_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                if 0.0 == 0.0:
                    value_4 = float('nan') if value_3 == 0.0 or math.isnan(value_3) else math.copysign(float('inf'), value_3 * math.copysign(1.0, 0.0))
                else:
                    value_4 = value_3 / 0.0
                local_t2p_l4107_f3efcf7733_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4108_5a8e364a50_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4109_22995f6435_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l4109_22995f6435_6
                            value_9 = local_t2p_l4106_b6111ee578_1.get()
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
                                value_16 = local_t2p_l4106_b6111ee578_1.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l4109_22995f6435_6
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
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_23)
                                local_t2p_l4110_f551861b4f_24 = value_24
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l4110_f551861b4f_24
                                value_27 = local_t2p_l4110_f551861b4f_24
                                value_28 = value_26 != value_27
                                if value_28:
                                    try:
                                        local_t2p_l4108_5a8e364a50_5 = True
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
                                value_29 = local_t2p_l4110_f551861b4f_24
                                value_30 = local_t2p_l4107_f3efcf7733_4
                                value_31 = value_29 > value_30
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l4110_f551861b4f_24
                                    value_34 = value_33 == 0.0
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l4107_f3efcf7733_4
                                        value_37 = value_36 == 0.0
                                        value_35 = value_37
                                    value_38 = value_35
                                    if value_35:
                                        value_39 = local_t2p_l4107_f3efcf7733_4
                                        if value_39 == 0.0:
                                            value_40 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_39))
                                        else:
                                            value_40 = 1.0 / value_39
                                        value_41 = value_40 < 0.0
                                        value_38 = value_41
                                    value_32 = value_38
                                if value_32:
                                    try:
                                        value_42 = local_t2p_l4110_f551861b4f_24
                                        local_t2p_l4107_f3efcf7733_4 = value_42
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
                                value_43 = local_t2p_l4109_22995f6435_6
                                value_44 = value_43 + 1.0
                                local_t2p_l4109_22995f6435_6 = value_44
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
                value_45 = local_t2p_l4108_5a8e364a50_5
                if value_45:
                    if 0.0 == 0.0:
                        value_47 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_47 = 0.0 / 0.0
                    value_46 = value_47
                else:
                    value_48 = local_t2p_l4107_f3efcf7733_4
                    value_46 = value_48
                value_49 = value_46
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f = False
def fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f(state, local_t2p_l4355_6722a799b8_0, local_t2p_l4356_179738b0be_1, local_t2p_l4357_784cea7dc8_2, local_t2p_l4358_a47eb8db5c_3, local_t2p_l4359_5eb4276d7b_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f = True
    with state._heap.frame(state, (local_t2p_l4355_6722a799b8_0, local_t2p_l4356_179738b0be_1, local_t2p_l4357_784cea7dc8_2, local_t2p_l4358_a47eb8db5c_3, local_t2p_l4359_5eb4276d7b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4355_6722a799b8_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    state._heap.poll()
                    value_10 = value_11
                else:
                    value_12 = local_t2p_l4355_6722a799b8_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l4358_a47eb8db5c_3.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l4359_5eb4276d7b_4.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_18, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_10 = value_21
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

def fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3(state, local_t2p_l4360_217da523b2_0, local_t2p_l4361_0f7ae1c850_1, local_t2p_l4362_e11180e598_2, local_t2p_l4363_77fc7a9483_3, local_t2p_l4364_4f27da44be_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3"
    with state._heap.frame(state, (local_t2p_l4360_217da523b2_0, local_t2p_l4361_0f7ae1c850_1, local_t2p_l4362_e11180e598_2, local_t2p_l4363_77fc7a9483_3, local_t2p_l4364_4f27da44be_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4360_217da523b2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4361_0f7ae1c850_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4363_77fc7a9483_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4364_4f27da44be_4.get()
                _stmt_stack[-1].append(value_11)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_12 = value_6.invoke(value_8, value_10, value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c = False
def fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c(state):
    "Generated function: fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c"
    global _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14614_b7f514f38c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2 = False
def fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2(state):
    "Generated function: fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2"
    global _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_a1ac8ac2f2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea = False
def fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea(state):
    "Generated function: fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea"
    global _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd = False
def fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_271328____15eb628768(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c = False
def fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_272569_done___ini_812ecb313c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5 = False
def fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273250_done___ini_54c80e0da5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273250____abdc915915(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877 = False
def fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83 = False
def fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81 = False
def fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_275214____048357f636(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f = False
def fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_276336_done___ini_f8db097b2f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b = False
def fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_408793_done___ini_735e73061b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9fdc8089f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f99b16bcd9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa7c310a1a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_79258f8114 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272180_done___ini_dd94d4b422(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4bb349980a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fefc3b65e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6aeb001e0b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6aeb001e0b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_274448_done___ini_7f3f46d877(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d1c9341d33 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_10acf7b4e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7eca0416f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac8c02ada0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc(state)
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
