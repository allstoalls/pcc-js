# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7 = False
def fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, local_t2p_l7271_58f80ea82f_0, local_t2p_l7272_a1ab45c335_1):
    "Generated function: fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7"
    global _linked_fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7 = True
    with state._heap.frame(state, (local_t2p_l7271_58f80ea82f_0, local_t2p_l7272_a1ab45c335_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7271_58f80ea82f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[9].get() if value_6._addressed & (1 << 9) else value_6._fields[9])
                value_8 = "Invalid regular expression: /" + value_7
                value_9 = value_8 + "/"
                value_10 = local_t2p_l7271_58f80ea82f_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                value_13 = value_9 + value_12
                value_14 = value_13 + ": "
                value_15 = local_t2p_l7272_a1ab45c335_1.get()
                value_16 = value_14 + value_15
                value_17 = value_16 + ""
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_4, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_20)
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
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l7273_53d5e7ceaf_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l7273_53d5e7ceaf_22)
                    value_25 = value_24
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

_linked_fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d = False
def fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d(state, local_t2p_l7631_db6b142b6e_0, local_t2p_l7632_4e62133237_1, local_t2p_l7633_4913572f6f_2, local_t2p_l7634_49af10e8e6_3):
    "Generated function: fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d"
    global _linked_fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d = True
    with state._heap.frame(state, (local_t2p_l7631_db6b142b6e_0, local_t2p_l7632_4e62133237_1, local_t2p_l7633_4913572f6f_2, local_t2p_l7634_49af10e8e6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l7635_71f616bdaa_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l7635_71f616bdaa_5)
                    value_8 = value_7
                local_t2p_l7636_28338a1012_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7637_f7ce9b2c3c_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l7637_f7ce9b2c3c_9
                            value_12 = value_11 * 2.0
                            value_13 = local_t2p_l7634_49af10e8e6_3.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l7634_49af10e8e6_3.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l7637_f7ce9b2c3c_9
                                value_23 = value_22 * 2.0
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_21.cells[value_25].get()
                                value_27 = value_26 < 0.0
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l7634_49af10e8e6_3.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l7637_f7ce9b2c3c_9
                                    value_32 = value_31 * 2.0
                                    value_33 = value_32 + 1.0
                                    value_34 = value_33
                                    if math.isnan(value_34):
                                        value_34 = 0
                                    elif math.isinf(value_34):
                                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                    else:
                                        value_34 = int(value_34)
                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                    if value_35 < 0 or value_35 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_36 = value_30.cells[value_35].get()
                                    value_37 = value_36 < 0.0
                                    value_28 = value_37
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l7636_28338a1012_8.get()
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = value_39.capacity
                                        try:
                                            value_39.cells.append(_Cell(value_40))
                                            value_42 = len(value_39.cells)
                                            value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                            if value_39.capacity != value_41:
                                                value_39.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    with _roots.heap.statement_context:
                                        value_43 = local_t2p_l7636_28338a1012_8.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l7632_4e62133237_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l7634_49af10e8e6_3.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l7637_f7ce9b2c3c_9
                                        value_50 = value_49 * 2.0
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
                                        value_54 = value_53
                                        if math.isnan(value_54):
                                            value_54 = 0
                                        elif math.isinf(value_54):
                                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                        else:
                                            value_54 = int(value_54)
                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                        value_56 = local_t2p_l7634_49af10e8e6_3.get()
                                        _stmt_stack[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l7637_f7ce9b2c3c_9
                                        value_59 = value_58 * 2.0
                                        value_60 = value_59 + 1.0
                                        value_61 = value_60
                                        if math.isnan(value_61):
                                            value_61 = 0
                                        elif math.isinf(value_61):
                                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                        else:
                                            value_61 = int(value_61)
                                        value_62 = int(value_61) & ((1 << 64) - 1)
                                        if value_62 < 0 or value_62 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_63 = value_57.cells[value_62].get()
                                        value_64 = value_63
                                        if math.isnan(value_64):
                                            value_64 = 0
                                        elif math.isinf(value_64):
                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                        else:
                                            value_64 = int(value_64)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        if value_55 < 0 or value_65 < value_55 or value_65 > len(value_46.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_66 = _roots.keep(bytearray())
                                        for value_67 in range(value_55, value_65):
                                            value_68 = _roots.keep(value_46.cells[value_67].get())
                                            if not (0 <= value_68 <= 65535) or int(value_68) != value_68:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_69 = int(value_68)
                                            value_66.append(value_69 & 255)
                                            value_66.append(value_69 >> 8)
                                        try:
                                            value_70 = value_66.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_71 = value_70
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_71,))
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = value_44.capacity
                                        try:
                                            value_44.cells.append(_Cell(value_72))
                                            value_74 = len(value_44.cells)
                                            value_44.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                                            if value_44.capacity != value_73:
                                                value_44.owner = object()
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
                                value_75 = local_t2p_l7637_f7ce9b2c3c_9
                                value_76 = value_75 + 1.0
                                local_t2p_l7637_f7ce9b2c3c_9 = value_76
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
                value_77 = local_t2p_l7636_28338a1012_8.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l7638_06b614c371_79 = value_79
                _roots.scopes[-1].append(local_t2p_l7638_06b614c371_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l7638_06b614c371_79
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("index")
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l7634_49af10e8e6_3.get()
                _stmt_stack[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = 0.0
                if math.isnan(value_87):
                    value_87 = 0
                elif math.isinf(value_87):
                    value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                else:
                    value_87 = int(value_87)
                value_88 = int(value_87) & ((1 << 64) - 1)
                if value_88 < 0 or value_88 >= len(value_86.cells):
                    raise PortableFault(1, None)
                value_89 = value_86.cells[value_88].get()
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_90,))
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_83, value_84, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l7638_06b614c371_79
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("input")
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l7633_4913572f6f_2.get()
                value_99 = value_98
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_99,))
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_96, value_97, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7639_cd93b5be1f_102 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7640_00496e7182_103 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_105 = local_t2p_l7640_00496e7182_103
                            value_106 = local_t2p_l7631_db6b142b6e_0.get()
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            value_108 = (value_107._fields[5].get() if value_107._addressed & (1 << 5) else value_107._fields[5])
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108.get()
                            value_110 = len(value_109.cells)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            value_112 = float(value_111)
                            value_113 = value_105 < value_112
                            value_114 = value_113
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_114:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l7631_db6b142b6e_0.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = (value_116._fields[5].get() if value_116._addressed & (1 << 5) else value_116._fields[5])
                                _stmt_stack[-1].append(value_117)
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l7640_00496e7182_103
                                value_120 = value_119
                                if math.isnan(value_120):
                                    value_120 = 0
                                elif math.isinf(value_120):
                                    value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                else:
                                    value_120 = int(value_120)
                                value_121 = int(value_120) & ((1 << 64) - 1)
                                if value_121 < 0 or value_121 >= len(value_118.cells):
                                    raise PortableFault(1, None)
                                value_122 = value_118.cells[value_121].get()
                                value_123 = value_122 != ""
                                if value_123:
                                    try:
                                        local_t2p_l7639_cd93b5be1f_102 = True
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
                                value_124 = local_t2p_l7640_00496e7182_103
                                value_125 = value_124 + 1.0
                                local_t2p_l7640_00496e7182_103 = value_125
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
            with _roots.heap.statement_context:
                value_126 = local_t2p_l7639_cd93b5be1f_102
                if value_126:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_128, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = value_131
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_132,))
                            _stmt_stack[-1].append(value_133)
                            local_t2p_l7641_8fcffd7bf7_133 = _roots.bind(_Cell(value_133))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l7642_66a3019bdf_134 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_136 = local_t2p_l7642_66a3019bdf_134
                                        value_137 = local_t2p_l7631_db6b142b6e_0.get()
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_138 = value_137.get()
                                        value_139 = (value_138._fields[5].get() if value_138._addressed & (1 << 5) else value_138._fields[5])
                                        if value_139 is None:
                                            raise PortableFault(1, None)
                                        value_140 = value_139.get()
                                        value_141 = len(value_140.cells)
                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                        value_143 = float(value_142)
                                        value_144 = value_136 < value_143
                                        value_145 = value_144
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_145:
                                        break
                                    try:
                                        def value_146():
                                            nonlocal local_t2p_l7639_cd93b5be1f_102, local_t2p_l7642_66a3019bdf_134
                                            with _roots.heap.statement_context:
                                                value_147 = local_t2p_l7631_db6b142b6e_0.get()
                                                _stmt_stack[-1].append(value_147)
                                                if value_147 is None:
                                                    raise PortableFault(1, None)
                                                value_148 = value_147.get()
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = (value_148._fields[5].get() if value_148._addressed & (1 << 5) else value_148._fields[5])
                                                _stmt_stack[-1].append(value_149)
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = local_t2p_l7642_66a3019bdf_134
                                                value_152 = value_151
                                                if math.isnan(value_152):
                                                    value_152 = 0
                                                elif math.isinf(value_152):
                                                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                                else:
                                                    value_152 = int(value_152)
                                                value_153 = int(value_152) & ((1 << 64) - 1)
                                                if value_153 < 0 or value_153 >= len(value_150.cells):
                                                    raise PortableFault(1, None)
                                                value_154 = value_150.cells[value_153].get()
                                                value_155 = value_154 != ""
                                                if value_155:
                                                    with _roots.heap.statement_context:
                                                        value_156 = local_t2p_l7641_8fcffd7bf7_133.get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l7631_db6b142b6e_0.get()
                                                        _stmt_stack[-1].append(value_159)
                                                        if value_159 is None:
                                                            raise PortableFault(1, None)
                                                        value_160 = value_159.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = (value_160._fields[5].get() if value_160._addressed & (1 << 5) else value_160._fields[5])
                                                        _stmt_stack[-1].append(value_161)
                                                        if value_161 is None:
                                                            raise PortableFault(1, None)
                                                        value_162 = value_161.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l7642_66a3019bdf_134
                                                        value_164 = value_163
                                                        if math.isnan(value_164):
                                                            value_164 = 0
                                                        elif math.isinf(value_164):
                                                            value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                                        else:
                                                            value_164 = int(value_164)
                                                        value_165 = int(value_164) & ((1 << 64) - 1)
                                                        if value_165 < 0 or value_165 >= len(value_162.cells):
                                                            raise PortableFault(1, None)
                                                        value_166 = value_162.cells[value_165].get()
                                                        value_167 = _Cell(value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = local_t2p_l7636_28338a1012_8.get()
                                                        _stmt_stack[-1].append(value_168)
                                                        if value_168 is None:
                                                            raise PortableFault(1, None)
                                                        value_169 = value_168.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = local_t2p_l7642_66a3019bdf_134
                                                        value_171 = value_170
                                                        if math.isnan(value_171):
                                                            value_171 = 0
                                                        elif math.isinf(value_171):
                                                            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                                        else:
                                                            value_171 = int(value_171)
                                                        value_172 = int(value_171) & ((1 << 64) - 1)
                                                        if value_172 < 0 or value_172 >= len(value_169.cells):
                                                            raise PortableFault(1, None)
                                                        value_173 = value_169.cells[value_172].get()
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_158, value_167, value_175)
                                                else:
                                                    pass
                                        value_146()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_177():
                                            nonlocal local_t2p_l7639_cd93b5be1f_102, local_t2p_l7642_66a3019bdf_134
                                            try:
                                                value_178 = local_t2p_l7642_66a3019bdf_134
                                                value_179 = value_178 + 1.0
                                                local_t2p_l7642_66a3019bdf_134 = value_179
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_177()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_180 = local_t2p_l7638_06b614c371_79
                            value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell("groups")
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l7641_8fcffd7bf7_133.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _storage._copy_37f69ecb266d05(value_184, False)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_182, value_183, value_186)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = local_t2p_l7638_06b614c371_79
                        value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell("groups")
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_190, value_191, value_193)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_195 = local_t2p_l7638_06b614c371_79
                value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                _roots.operands[0].append(value_196)
                return value_196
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

_linked_fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c = False
def fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c(state, local_t2p_l7673_462af914dd_0):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c"
    global _linked_fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c, unit_ac2a4879f67a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c = True
    with state._heap.frame(state, (local_t2p_l7673_462af914dd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7673_462af914dd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226(state, value_4, value_6)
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

_linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7 = False
def fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7(state, local_t2p_l7682_ba29a7c7fb_0, local_t2p_l7683_aab61db4fa_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7, unit_ac2a4879f67a, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7 = True
    with state._heap.frame(state, (local_t2p_l7682_ba29a7c7fb_0, local_t2p_l7683_aab61db4fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7682_ba29a7c7fb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l7682_ba29a7c7fb_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l7684_99c0037dae_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l7684_99c0037dae_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l7684_99c0037dae_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 24
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l7684_99c0037dae_10
                                    if value_16.tag != 24:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.cells[0].get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = local_t2p_l7682_ba29a7c7fb_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l7683_aab61db4fa_1.get()
                                    _stmt_stack[-1].append(value_20)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_17.invoke(value_19, value_20)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l7682_ba29a7c7fb_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_receiverText_32943____3bcc1a63a3(state, value_24)
                value_26 = "Method %RegExpStringIteratorPrototype%.next called on incompatible receiver " + value_25
                value_27 = value_26 + ""
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_28)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db(state, local_t2p_l7685_a9cf196b34_0, local_t2p_l7686_981de034eb_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db, unit_51fda80c043a, unit_5a6dc32cde16, unit_8bbb157562b1, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_ea7d341df42a, unit_efc399a19347, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db = True
    with state._heap.frame(state, (local_t2p_l7685_a9cf196b34_0, local_t2p_l7686_981de034eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7686_981de034eb_1.get()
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
                    value_10 = local_t2p_l7686_981de034eb_1.get()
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
                local_t2p_l7687_d38a081bba_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7685_a9cf196b34_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c(state, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l7688_4895c1d44d_23 = value_23
                _roots.scopes[-1].append(local_t2p_l7688_4895c1d44d_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l7685_a9cf196b34_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("flags")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_30)
                local_t2p_l7689_0719e40f73_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l7688_4895c1d44d_23
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l7685_a9cf196b34_0.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        value_38 = _Cell(value_37)
                        value_39 = local_t2p_l7689_0719e40f73_31
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_40,))
                        value_42 = _Cell(value_41)
                        value_43 = _Vector([value_38, value_42], 2)
                        local_t2p_l7690_4b492216d7_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l7690_4b492216d7_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_35, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l7691_838057f545_48 = value_48
                _roots.scopes[-1].append(local_t2p_l7691_838057f545_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l7691_838057f545_48
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7685_a9cf196b34_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_52, value_53, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_65 = local_t2p_l7691_838057f545_48
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l7687_d38a081bba_18
                        value_68 = local_t2p_l7689_0719e40f73_31
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(103.0)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_69, value_70)
                        value_72 = local_t2p_l7689_0719e40f73_31
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(117.0)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_73, value_74)
                        value_76 = value_75
                        if not value_75:
                            value_77 = local_t2p_l7689_0719e40f73_31
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(118.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_78, value_79)
                            value_76 = value_80
                        value_81 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_42490___df7e535a5d(value_66, value_67, value_71, value_76, False, False))
                        local_t2p_l7692_29b48821aa_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l7692_29b48821aa_81)
                    value_84 = value_83
                local_t2p_l7693_186dc378c9_84 = value_84
                _roots.scopes[-1].append(local_t2p_l7693_186dc378c9_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l7693_186dc378c9_84
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                def value_88(capture0):
                    def invoke(argument1, argument2):
                        return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        return value_88(value_90)
                    return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79), (state, capture0,))
                value_91 = _roots.keep(value_88(value_87))
                local_t2p_l7694_23b0600ba5_91 = value_91
                _roots.scopes[-1].append(local_t2p_l7694_23b0600ba5_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0.get()
                _stmt_stack[-1].append(value_93)
                value_94 = value_93
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l7694_23b0600ba5_91
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(24, [value_98])
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_96, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = value_101
                _stmt_stack[-1].append(value_102)
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_102,))
                _stmt_stack[-1].append(value_103)
                _roots.operands[0].append(value_103)
                return value_103
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45 = False
def fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45 = True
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
                value_3 = _Cell("ignoreCase")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get ignoreCase")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("i")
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10 = False
def fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_e6652cdee45c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57875____a8d3f2ca10 = True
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
                value_3 = _Cell("search")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.search]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100), (state, ))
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

def fn_t2p_rt_regexp_ts_compiledPrograms_1910___0fe724baf9(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledPrograms_1910___0fe724baf9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45819_a1626908bb_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45819_a1626908bb_1)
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

def fn_t2p_rt_regexp_ts_caseAliases_1990___init_e3a4fe79cd(state):
    "Generated function: fn_t2p_rt_regexp_ts_caseAliases_1990___init_e3a4fe79cd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in (181.0, 924.0, 956.0, 931.0, 962.0, 963.0, 383.0, 8490.0,)]
                        value_2 = _Vector(value_1, 8)
                        local_t2p_l45821_39c3a72676_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l45821_39c3a72676_2)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5 = False
def fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55791_done___in_14e2ba26a5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_55791____6ec4229637(state)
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

def fn_t2p_rt_regexp_ts_t2p_top_56268_done___in_1bf72e1490(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56268_done___in_1bf72e1490"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_56268____11fdf74f45(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036(state)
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
