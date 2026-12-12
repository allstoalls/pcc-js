# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86 = False
def fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86(state, local_t2p_l842_6642327029_0, local_t2p_l843_fa5e63dcb0_1, local_t2p_l844_629c53ca5e_2, local_t2p_l845_203952d32f_3, local_t2p_l846_4f06959680_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86"
    global _linked_fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDefineAccessor_32072____af62a63f86 = True
    with state._heap.frame(state, (local_t2p_l842_6642327029_0, local_t2p_l843_fa5e63dcb0_1, local_t2p_l844_629c53ca5e_2, local_t2p_l845_203952d32f_3, local_t2p_l846_4f06959680_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l842_6642327029_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 6
                if value_8:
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
                value_9 = local_t2p_l842_6642327029_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l843_fa5e63dcb0_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l844_629c53ca5e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l845_203952d32f_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l846_4f06959680_4.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_11, value_13, value_16, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411 = False
def fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411(state, local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411"
    global _linked_fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411 = True
    with state._heap.frame(state, (local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l847_6e7a22aa7c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l848_a567c30fd7_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l849_f06c4e3c00_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_6, value_10, value_13)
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

_linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb = False
def fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb"
    global _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb = True
    with state._heap.frame(state, (local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l947_dfaeb78d22_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l947_dfaeb78d22_0.get()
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
                    value_14 = value_13 != 3
                    value_7 = value_14
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: missing array length storage")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l947_dfaeb78d22_0.get()
                if value_17.tag != 6:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                if value_20.tag != 3:
                    raise PortableFault(1, None)
                value_21 = value_20.cells[2].get()
                local_t2p_l950_7de07bd2bf_21 = value_21
                _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l950_7de07bd2bf_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                value_26 = not (value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l949_8b2ab5495f_2.get()
                        if value_27:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l947_dfaeb78d22_0.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("length")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_30, value_33)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l948_6a49b6293e_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_37)
                local_t2p_l951_11288e5c97_38 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l948_6a49b6293e_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_42)
                local_t2p_l952_472874aa9d_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l951_11288e5c97_38
                value_46 = local_t2p_l952_472874aa9d_43
                value_47 = value_45 != value_46
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_52)
                        _stmt_stack[-1].append(value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l950_7de07bd2bf_21
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                value_57 = not (value_56)
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l951_11288e5c97_38
                    value_60 = local_t2p_l950_7de07bd2bf_21
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                    value_63 = value_59 != value_62
                    value_58 = value_63
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l949_8b2ab5495f_2.get()
                        if value_64:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l947_dfaeb78d22_0.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell("length")
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_67, value_70)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l947_dfaeb78d22_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72.tag != 6:
                    raise PortableFault(1, None)
                value_73 = value_72._read(0)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l951_11288e5c97_38
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3(state, value_74, value_76)
                local_t2p_l953_200146000a_77 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l953_200146000a_77
                value_80 = value_79 >= 0.0
                value_81 = value_80
                if value_80:
                    value_82 = local_t2p_l949_8b2ab5495f_2.get()
                    value_81 = value_82
                if value_81:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_83 = local_t2p_l953_200146000a_77
                                local_t2p_l954_f29885f9c6_83 = value_83
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l954_f29885f9c6_83
                            value_86 = value_85 == 0.0
                            if value_86:
                                value_87 = "0"
                            else:
                                value_88 = local_t2p_l954_f29885f9c6_83
                                value_89 = _roots.keep(_t2p_float_text(value_88, 64, "Decimal"))
                                value_87 = value_89
                            value_90 = _roots.keep(value_87)
                        value_91 = "Cannot delete property '" + value_90
                        value_92 = value_91 + "' of [object Array]"
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_93)
                        _stmt_stack[-1].append(value_94)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayElements_54642____88f991985f = False
def fn_t2p_rt_core_ts_arrayElements_54642____88f991985f(state, local_t2p_l997_2b492acdb8_0):
    "Generated function: fn_t2p_rt_core_ts_arrayElements_54642____88f991985f"
    global _linked_fn_t2p_rt_core_ts_arrayElements_54642____88f991985f, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayElements_54642____88f991985f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayElements_54642____88f991985f = True
    with state._heap.frame(state, (local_t2p_l997_2b492acdb8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l998_cf72a4614e_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l998_cf72a4614e_2)
                    value_5 = value_4
                local_t2p_l999_3cd42adecc_5 = value_5
                _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l997_2b492acdb8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_9)
                local_t2p_l1000_690feb8b54_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1001_6a48753693_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l1001_6a48753693_11
                            value_14 = local_t2p_l1000_690feb8b54_10
                            value_15 = value_13 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l999_3cd42adecc_5
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l997_2b492acdb8_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1001_6a48753693_11
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_21, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_24))
                                    value_26 = len(value_18.cells)
                                    value_18.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_18.capacity != value_25:
                                        value_18.owner = object()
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
                                value_27 = local_t2p_l1001_6a48753693_11
                                value_28 = value_27 + 1.0
                                local_t2p_l1001_6a48753693_11 = value_28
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
                value_29 = local_t2p_l999_3cd42adecc_5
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

_linked_fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324 = False
def fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324(state, local_t2p_l1044_8a09be45bd_0, local_t2p_l1045_ab2d5a769b_1, local_t2p_l1046_8a5979f102_2, local_t2p_l1047_ebda1aa032_3):
    "Generated function: fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324"
    global _linked_fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsModuleFunction_60307____54a354d324 = True
    with state._heap.frame(state, (local_t2p_l1044_8a09be45bd_0, local_t2p_l1045_ab2d5a769b_1, local_t2p_l1046_8a5979f102_2, local_t2p_l1047_ebda1aa032_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1048_766e164b27_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l1048_766e164b27_4
                            value_7 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l1048_766e164b27_4
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l1044_8a09be45bd_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    try:
                                        value_24 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = local_t2p_l1048_766e164b27_4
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
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l1048_766e164b27_4
                                value_34 = value_33 + 1.0
                                local_t2p_l1048_766e164b27_4 = value_34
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
                value_35 = local_t2p_l1045_ab2d5a769b_1.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1047_ebda1aa032_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_36, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l1049_1a0bc7ea77_39 = value_39
                _roots.scopes[-1].append(local_t2p_l1049_1a0bc7ea77_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1049_1a0bc7ea77_39
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 6
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l1049_1a0bc7ea77_39
                        if value_44.tag != 6:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("length")
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1046_8a5979f102_2.get()
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_46, value_47, value_51, value_52, value_53, value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l1044_8a09be45bd_0.get()
                        value_59 = local_t2p_l1049_1a0bc7ea77_39
                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(value_58, value_60)
                        local_t2p_l1050_c6e972a369_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l1050_c6e972a369_61)
                    value_64 = value_63
                value_65 = value_57.capacity
                try:
                    value_57.cells.append(_Cell(value_64))
                    value_66 = len(value_57.cells)
                    value_57.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                    if value_57.capacity != value_65:
                        value_57.owner = object()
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
                value_67 = local_t2p_l1049_1a0bc7ea77_39
                value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                _roots.operands[0].append(value_68)
                return value_68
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

_linked_fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b = False
def fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, local_t2p_l1102_f3c56e2d52_0, local_t2p_l1103_a74c1398dc_1, local_t2p_l1104_b2e9ccb814_2, local_t2p_l1105_9b84fb5548_3, local_t2p_l1106_9c8d00aa3c_4):
    "Generated function: fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b"
    global _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b, unit_73e301235121, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b = True
    with state._heap.frame(state, (local_t2p_l1102_f3c56e2d52_0, local_t2p_l1103_a74c1398dc_1, local_t2p_l1104_b2e9ccb814_2, local_t2p_l1105_9b84fb5548_3, local_t2p_l1106_9c8d00aa3c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1106_9c8d00aa3c_4.get()
                value_7 = value_6 == ""
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: source host function needs its original text")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        _roots.operands[0].append(value_9)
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
                value_10 = local_t2p_l1102_f3c56e2d52_0.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1103_a74c1398dc_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1104_b2e9ccb814_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1107_9cec19b6df_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1107_9cec19b6df_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1107_9cec19b6df_16
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 6
                if value_20:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l1107_9cec19b6df_16
                            if value_23.tag != 6:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        value_27 = local_t2p_l1102_f3c56e2d52_0.get()
                        value_28 = _Cell(value_27)
                        value_29 = local_t2p_l1104_b2e9ccb814_2.get()
                        value_30 = _Cell(value_29)
                        value_31 = local_t2p_l1105_9b84fb5548_3.get()
                        value_32 = _Cell(value_31)
                        value_33 = local_t2p_l1106_9c8d00aa3c_4.get()
                        value_34 = _Cell(value_33)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_28, value_30, value_32, value_34])
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(5).value = _storage._store_798546d244897c(value_22._cell(5).value, value_35)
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
                value_36 = local_t2p_l1107_9cec19b6df_16
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _roots.operands[0].append(value_37)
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

_linked_fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f = False
def fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f(state, local_t2p_l1189_3bb59b895a_0, local_t2p_l1190_7168b3a1f4_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f"
    global _linked_fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f = True
    with state._heap.frame(state, (local_t2p_l1189_3bb59b895a_0, local_t2p_l1190_7168b3a1f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1189_3bb59b895a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1189_3bb59b895a_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l1190_7168b3a1f4_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_9, value_12)
                    value_14 = not (value_13)
                    value_6 = value_14
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: replacement super receivers need the derived this/newTarget protocol")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad = False
def fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad(state, local_t2p_l1217_1b81d688bf_0):
    "Generated function: fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad"
    global _linked_fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad = True
    with state._heap.frame(state, (local_t2p_l1217_1b81d688bf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1217_1b81d688bf_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6(state, value_3, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1218_4fbac1cb27_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1218_4fbac1cb27_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1218_4fbac1cb27_9
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("prototype")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1219_c8cb06d6da_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1219_c8cb06d6da_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1219_c8cb06d6da_15
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 6
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1219_c8cb06d6da_15
                        if value_20.tag != 6:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("name")
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1217_1b81d688bf_0.get()
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_22, value_23, value_27, value_28, value_29, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1219_c8cb06d6da_15
                        if value_32.tag != 6:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("message")
                        _stmt_stack[-1].append(value_35)
                        value_36 = ""
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(True)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_34, value_35, value_38, value_39, value_40, value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l1218_4fbac1cb27_9
                value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                value_45 = value_44 == 6
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1218_4fbac1cb27_9
                        if value_46.tag != 6:
                            raise PortableFault(1, None)
                        value_47 = value_46._read(0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1217_1b81d688bf_0.get()
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_48, value_50)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l1218_4fbac1cb27_9
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f = False
def fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f(state):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f"
    global _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_94288____a3189bdf4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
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
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l1283_c52587626a_9 = _roots.bind(_Cell(value_9))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l1283_c52587626a_9.get()
                            value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                            state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b.value, value_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l1283_c52587626a_9.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                            value_15 = value_14 == 6
                            if value_15:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_16 = local_t2p_l1283_c52587626a_9.get()
                                        _stmt_stack[-1].append(value_16)
                                        if value_16.tag != 6:
                                            raise PortableFault(1, None)
                                        value_17 = value_16._read(0)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell("for")
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell("for")
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_21)
                                        def value_22():
                                            def invoke(argument0, argument1):
                                                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolFor_92370____67f4a1098e(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_22()
                                            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolFor_92370____67f4a1098e, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolFor_92370____67f4a1098e), (state, ))
                                        value_23 = _roots.keep(value_22())
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_20, value_21, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(False)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(True)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(True)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_18, value_19, value_26, value_27, value_28, value_29)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l1283_c52587626a_9.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 6:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_36)
                                        def value_37():
                                            def invoke(argument0, argument1):
                                                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolKeyFor_92485____a0d782123a(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_37()
                                            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolKeyFor_92485____a0d782123a, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolKeyFor_92485____a0d782123a), (state, ))
                                        value_38 = _roots.keep(value_37())
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_35, value_36, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(False)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(True)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(True)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_41, value_42, value_43, value_44)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_46 = local_t2p_l1283_c52587626a_9.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46.tag != 6:
                                            raise PortableFault(1, None)
                                        value_47 = value_46._read(0)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell("prototype")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(False)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_48, value_49, value_53, value_54, value_55, value_56)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_58():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_59 = [_Cell(item) for item in ("asyncIterator", "hasInstance", "isConcatSpreadable", "iterator", "match", "matchAll", "replace", "search", "species", "split", "toPrimitive", "toStringTag", "unscopables", "dispose", "asyncDispose",)]
                                                    value_60 = _Vector(value_59, 15)
                                                    local_t2p_l1284_8eb395771a_60 = _roots.bind(_Cell(value_60))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_62 = _roots.keep(local_t2p_l1284_8eb395771a_60)
                                                value_63 = value_62
                                            return value_63
                                        value_64 = _roots.keep(value_58())
                                        local_t2p_l1285_349f76df3f_64 = _roots.bind(_Cell(value_64))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_66():
                                            try:
                                                local_t2p_l1286_6858a65314_66 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_68 = local_t2p_l1286_6858a65314_66
                                                        value_69 = local_t2p_l1285_349f76df3f_64.get()
                                                        if value_69 is None:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_69.get()
                                                        value_71 = len(value_70.cells)
                                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                                        value_73 = float(value_72)
                                                        value_74 = value_68 < value_73
                                                        value_75 = value_74
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_75:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_76 = local_t2p_l1283_c52587626a_9.get()
                                                            _stmt_stack[-1].append(value_76)
                                                            if value_76.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_77 = value_76._read(0)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l1285_349f76df3f_64.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = local_t2p_l1286_6858a65314_66
                                                            value_82 = value_81
                                                            if math.isnan(value_82):
                                                                value_82 = 0
                                                            elif math.isinf(value_82):
                                                                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                            else:
                                                                value_82 = int(value_82)
                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                            if value_83 < 0 or value_83 >= len(value_80.cells):
                                                                raise PortableFault(1, None)
                                                            value_84 = value_80.cells[value_83].get()
                                                            value_85 = _Cell(value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = local_t2p_l1285_349f76df3f_64.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            if value_86 is None:
                                                                raise PortableFault(1, None)
                                                            value_87 = value_86.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = local_t2p_l1286_6858a65314_66
                                                            value_89 = value_88
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_87.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_87.cells[value_90].get()
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(False)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(False)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(False)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_78, value_85, value_94, value_95, value_96, value_97)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_99 = local_t2p_l1286_6858a65314_66
                                                            value_100 = value_99 + 1.0
                                                            local_t2p_l1286_6858a65314_66 = value_100
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_66()
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l1283_c52587626a_9.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101.tag != 6:
                                            raise PortableFault(1, None)
                                        value_102 = value_101._read(0)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell("Symbol")
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_103, value_104)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_106 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("constructor")
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1283_c52587626a_9.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_107, value_108, value_111, value_112, value_113, value_114)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_116 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("toString")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell("toString")
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(0.0)
                            _stmt_stack[-1].append(value_120)
                            def value_121():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_121()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolToString_93842____82b39a86d8), (state, ))
                            value_122 = _roots.keep(value_121())
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_119, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(False)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_117, value_118, value_125, value_126, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_130 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(0.0)
                            _stmt_stack[-1].append(value_134)
                            def value_135():
                                def invoke(argument0, argument1):
                                    return unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_135()
                                return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1), (state, ))
                            value_136 = _roots.keep(value_135())
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_133, value_134, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(True)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(True)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_131, value_132, value_139, value_140, value_141, value_142)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_144 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("description")
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("get description")
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(0.0)
                            _stmt_stack[-1].append(value_148)
                            def value_149():
                                def invoke(argument0, argument1):
                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_149()
                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_symbolDescription_94044___d6dd54b26c), (state, ))
                            value_150 = _roots.keep(value_149())
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_147, value_148, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(False)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_145, value_146, value_153, value_155, value_156)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_158 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell("toPrimitive")
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("[Symbol.toPrimitive]")
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(1.0)
                            _stmt_stack[-1].append(value_164)
                            def value_165():
                                def invoke(argument0, argument1):
                                    return unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_165()
                                return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc), (state, ))
                            value_166 = _roots.keep(value_165())
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_163, value_164, value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(False)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(False)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(True)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_159, value_162, value_169, value_170, value_171, value_172)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_174 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(False)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_175, value_178, value_181, value_182, value_183, value_184)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_186 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell("Symbol.prototype")
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_187, value_188)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_190 = state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b.get()
                value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                _roots.operands[0].append(value_191)
                return value_191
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

_linked_fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19 = False
def fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19"
    global _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19 = True
    with state._heap.frame(state, (local_t2p_l1307_19d812566a_0, local_t2p_l1308_189a6aafe6_1, local_t2p_l1309_270e541cf8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1307_19d812566a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Cannot define a property on a non-object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_7)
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
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1310_3613d8cd44_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1310_3613d8cd44_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1310_3613d8cd44_15
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("value")
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1309_270e541cf8_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_19, value_20, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1310_3613d8cd44_15
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("writable")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_27, value_28, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1310_3613d8cd44_15
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("enumerable")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_35, value_36, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1310_3613d8cd44_15
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("configurable")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_43, value_44, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l1307_19d812566a_0.get()
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        value_53 = _Cell(value_52)
                        value_54 = local_t2p_l1308_189a6aafe6_1.get()
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        value_56 = _Cell(value_55)
                        value_57 = local_t2p_l1310_3613d8cd44_15
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        value_59 = _Cell(value_58)
                        value_60 = _Vector([value_53, value_56, value_59], 3)
                        local_t2p_l1311_97e8d11cca_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l1311_97e8d11cca_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, value_50, value_64)
                _stmt_stack[-1].append(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_num_110405____fbf3510578 = False
def fn_t2p_rt_core_ts_num_110405____fbf3510578(state, local_t2p_l1402_bacab908d2_0):
    "Generated function: fn_t2p_rt_core_ts_num_110405____fbf3510578"
    global _linked_fn_t2p_rt_core_ts_num_110405____fbf3510578, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_num_110405____fbf3510578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_num_110405____fbf3510578 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1402_bacab908d2_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1402_bacab908d2_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_argUnits_110910____2470e3c625 = False
def fn_t2p_rt_core_ts_argUnits_110910____2470e3c625(state, local_t2p_l1408_9f7670c680_0, local_t2p_l1409_8ad94046d1_1):
    "Generated function: fn_t2p_rt_core_ts_argUnits_110910____2470e3c625"
    global _linked_fn_t2p_rt_core_ts_argUnits_110910____2470e3c625, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_argUnits_110910____2470e3c625:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_argUnits_110910____2470e3c625 = True
    with state._heap.frame(state, (local_t2p_l1408_9f7670c680_0, local_t2p_l1409_8ad94046d1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1408_9f7670c680_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l1409_8ad94046d1_1.get()
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                        value_10 = value_9.encode('utf-16-le')
                        def value_11(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_12 = _roots.keep(value_11(value_10))
                        local_t2p_l1410_94bf5acd57_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l1410_94bf5acd57_12)
                    value_15 = value_14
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

_linked_fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389 = False
def fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, local_t2p_l1438_abc0c0ef06_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389"
    global _linked_fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389 = True
    with state._heap.frame(state, (local_t2p_l1438_abc0c0ef06_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1438_abc0c0ef06_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_4)
                local_t2p_l1439_1cd52adf1f_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1439_1cd52adf1f_5
                if 0.0 == 0.0:
                    value_8 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_8 = 1.0 / 0.0
                value_9 = value_7 == value_8
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l1439_1cd52adf1f_5
                    value_12 = -(1.0)
                    if 0.0 == 0.0:
                        value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                    else:
                        value_13 = value_12 / 0.0
                    value_14 = value_11 == value_13
                    value_10 = value_14
                if value_10:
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
                value_15 = local_t2p_l1439_1cd52adf1f_5
                if 4294967296.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 4294967296.0)
                    except ValueError:
                        value_16 = float('nan')
                local_t2p_l1440_c582685831_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1440_c582685831_16
                value_19 = value_18 == 0.0
                if value_19:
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
                value_20 = local_t2p_l1440_c582685831_16
                value_21 = value_20 < 0.0
                if value_21:
                    value_23 = local_t2p_l1440_c582685831_16
                    value_24 = value_23 + 4294967296.0
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l1440_c582685831_16
                    value_22 = value_25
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

_linked_fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312 = False
def fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312(state, local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1):
    "Generated function: fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312"
    global _linked_fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312 = True
    with state._heap.frame(state, (local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1537_806582c30e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1538_ad9b9c5e2f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("padStart")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1(state, value_5, value_7, value_8, value_9)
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

def fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1(state, local_t2p_l1783_c846255eaf_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1"
    with state._heap.frame(state, (local_t2p_l1783_c846255eaf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1783_c846255eaf_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1783_c846255eaf_0.get()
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
                    value_12 = value_11 == 3
                    value_5 = value_12
                if value_5:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l1783_c846255eaf_0.get()
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                            if value_18.tag != 3:
                                raise PortableFault(1, None)
                            value_19 = value_18.cells[2].get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_14 = value_20
                        except PortableFault as value_21:
                            value_13 = value_21
                            value_14 = None
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(1).value = False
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

_linked_fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc = False
def fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc(state, local_t2p_l2003_7af383778a_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc"
    global _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_1_c3b9a14dbc = True
    with state._heap.frame(state, (local_t2p_l2003_7af383778a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2003_7af383778a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l2003_7af383778a_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_8 = state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_37f69ecb266d05(value_7, value_9)
                    value_11 = value_10
                    if not value_10:
                        value_12 = local_t2p_l2003_7af383778a_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._equal_37f69ecb266d05(value_13, value_15)
                        value_11 = value_16
                    value_17 = value_11
                    if not value_11:
                        value_18 = local_t2p_l2003_7af383778a_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._equal_37f69ecb266d05(value_19, value_21)
                        value_17 = value_22
                    value_23 = value_17
                    if not value_17:
                        value_24 = local_t2p_l2003_7af383778a_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._equal_37f69ecb266d05(value_25, value_27)
                        value_23 = value_28
                    value_5 = value_23
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: this builtin constructor needs its original allocation protocol")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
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
                value_31 = local_t2p_l2003_7af383778a_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_33)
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
                value_35 = local_t2p_l2003_7af383778a_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                value_37 = value_36 != 6
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l2003_7af383778a_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_40)
                        value_42 = "" + value_41
                        value_43 = value_42 + " is not a constructor"
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_44)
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
                value_46 = local_t2p_l2003_7af383778a_0.get()
                if value_46.tag != 6:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                value_50 = _storage._copy_798546d244897c(value_49, False)
                local_t2p_l2004_c38ca3cb0f_50 = value_50
                _roots.scopes[-1].append(local_t2p_l2004_c38ca3cb0f_50)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2005_5e6587bdf0_51 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2004_c38ca3cb0f_50
                value_55 = _storage._read_tag_798546d244897c(value_53, _stmt_stack[-1])
                value_56 = value_55 == 5
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2004_c38ca3cb0f_50
                        if value_57.tag != 5:
                            raise PortableFault(1, None)
                        value_58 = value_57.cells[3].get()
                        value_59 = value_58 == ""
                        value_60 = value_59
                        if not value_59:
                            value_61 = local_t2p_l2004_c38ca3cb0f_50
                            if value_61.tag != 5:
                                raise PortableFault(1, None)
                            value_62 = value_61.cells[3].get()
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43(state, value_63)
                            value_65 = value_64 > 100.0
                            value_60 = value_65
                        if value_60:
                            _stmt_stack.append([])
                            try:
                                value_66 = _Cell("t2p: constructor diagnostics need original callable runtime text")
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_66)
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
                        value_68 = local_t2p_l2004_c38ca3cb0f_50
                        if value_68.tag != 5:
                            raise PortableFault(1, None)
                        value_69 = value_68.cells[3].get()
                        local_t2p_l2005_5e6587bdf0_51 = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l2004_c38ca3cb0f_50
                        value_72 = _storage._read_tag_798546d244897c(value_70, _stmt_stack[-1])
                        value_73 = value_72 == 9
                        if value_73:
                            try:
                                value_74 = local_t2p_l2004_c38ca3cb0f_50
                                if value_74.tag != 9:
                                    raise PortableFault(1, None)
                                value_75 = value_74.cells[0].get()
                                value_76 = "function " + value_75
                                value_77 = value_76 + "() { [native code] }"
                                local_t2p_l2005_5e6587bdf0_51 = value_77
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l2004_c38ca3cb0f_50
                                value_80 = _storage._read_tag_798546d244897c(value_78, _stmt_stack[-1])
                                value_81 = value_80 == 3
                                if value_81:
                                    try:
                                        local_t2p_l2005_5e6587bdf0_51 = "[object Array]"
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_82 = local_t2p_l2004_c38ca3cb0f_50
                                        value_84 = _storage._read_tag_798546d244897c(value_82, _stmt_stack[-1])
                                        value_85 = value_84 == 0
                                        value_86 = value_85
                                        if value_85:
                                            value_87 = local_t2p_l2003_7af383778a_0.get()
                                            _stmt_stack[-1].append(value_87)
                                            if value_87.tag != 6:
                                                raise PortableFault(1, None)
                                            value_88 = value_87._read(0)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_91, value_95)
                                            value_86 = value_96
                                        if value_86:
                                            def value_97():
                                                nonlocal local_t2p_l2005_5e6587bdf0_51
                                                try:
                                                    local_t2p_l2005_5e6587bdf0_51 = "#<Object>"
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_97()
                                        else:
                                            def value_98():
                                                nonlocal local_t2p_l2005_5e6587bdf0_51
                                                with _roots.heap.statement_context:
                                                    value_99 = _Cell("t2p: constructor diagnostics need original side-effect-free object inspection")
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_98()
                            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l2005_5e6587bdf0_51
                value_102 = "" + value_101
                value_103 = value_102 + " is not a constructor"
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_104)
                _stmt_stack[-1].append(value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_ordinaryPropertyTarget_16_c53f4528d7(state, local_t2p_l2020_a4e788f130_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryPropertyTarget_16_c53f4528d7"
    with state._heap.frame(state, (local_t2p_l2020_a4e788f130_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2020_a4e788f130_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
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
            try:
                value_5 = local_t2p_l2020_a4e788f130_0.get()
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_798546d244897c(value_8, False)
                local_t2p_l2021_6c11494aa6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2021_6c11494aa6_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2021_6c11494aa6_9
                value_13 = _storage._read_tag_798546d244897c(value_11, None)
                value_14 = value_13 == 0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l2021_6c11494aa6_9
                    value_18 = _storage._read_tag_798546d244897c(value_16, None)
                    value_19 = value_18 == 1
                    value_15 = value_19
                value_20 = value_15
                if not value_15:
                    value_21 = local_t2p_l2021_6c11494aa6_9
                    value_23 = _storage._read_tag_798546d244897c(value_21, None)
                    value_24 = value_23 == 5
                    value_20 = value_24
                value_25 = value_20
                if not value_20:
                    value_26 = local_t2p_l2021_6c11494aa6_9
                    value_28 = _storage._read_tag_798546d244897c(value_26, None)
                    value_29 = value_28 == 4
                    value_25 = value_29
                value_30 = value_25
                if not value_25:
                    value_31 = local_t2p_l2021_6c11494aa6_9
                    value_33 = _storage._read_tag_798546d244897c(value_31, None)
                    value_34 = value_33 == 6
                    value_30 = value_34
                value_35 = value_30
                if not value_30:
                    value_36 = local_t2p_l2021_6c11494aa6_9
                    value_38 = _storage._read_tag_798546d244897c(value_36, None)
                    value_39 = value_38 == 7
                    value_35 = value_39
                value_40 = value_35
                if not value_35:
                    value_41 = local_t2p_l2021_6c11494aa6_9
                    value_43 = _storage._read_tag_798546d244897c(value_41, None)
                    value_44 = value_43 == 9
                    value_40 = value_44
                value_45 = value_40
                if not value_40:
                    value_46 = local_t2p_l2021_6c11494aa6_9
                    value_48 = _storage._read_tag_798546d244897c(value_46, None)
                    value_49 = value_48 == 10
                    value_45 = value_49
                value_50 = value_45
                if not value_45:
                    value_51 = local_t2p_l2021_6c11494aa6_9
                    value_53 = _storage._read_tag_798546d244897c(value_51, None)
                    value_54 = value_53 == 11
                    value_50 = value_54
                value_55 = value_50
                if not value_50:
                    value_56 = local_t2p_l2021_6c11494aa6_9
                    value_58 = _storage._read_tag_798546d244897c(value_56, None)
                    value_59 = value_58 == 8
                    value_55 = value_59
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

_linked_fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d = False
def fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d(state, local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d"
    global _linked_fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d = True
    with state._heap.frame(state, (local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2035_adac0e9c46_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2036_27cc9f395a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2037_9cbfb3c1ef_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2038_28969877e9_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce(state, value_7, value_10, value_13, value_16, value_17)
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

_linked_fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2 = False
def fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2(state, local_t2p_l2064_4787004fb5_0, local_t2p_l2065_f818bd569b_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2"
    global _linked_fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2 = True
    with state._heap.frame(state, (local_t2p_l2064_4787004fb5_0, local_t2p_l2065_f818bd569b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2065_f818bd569b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 6
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getOwnPropertyDescriptor called on non-object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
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
                value_11 = local_t2p_l2064_4787004fb5_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2065_f818bd569b_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_13, value_15)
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

_linked_fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b = False
def fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b(state, local_t2p_l2073_d9ae32f1cd_0, local_t2p_l2074_aa09c032c7_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b"
    global _linked_fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b = True
    with state._heap.frame(state, (local_t2p_l2073_d9ae32f1cd_0, local_t2p_l2074_aa09c032c7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2074_aa09c032c7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 6
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getPrototypeOf called on non-object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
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
                value_11 = local_t2p_l2073_d9ae32f1cd_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2074_aa09c032c7_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c(state, value_13, value_15)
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

_linked_fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef = False
def fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef(state, local_t2p_l2126_883c1cfee5_0):
    "Generated function: fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef"
    global _linked_fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef = True
    with state._heap.frame(state, (local_t2p_l2126_883c1cfee5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l2127_9e69c2e225_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2127_9e69c2e225_2)
                    value_5 = value_4
                local_t2p_l2128_b9cd7f34da_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2128_b9cd7f34da_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2129_037c0c526d_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l2129_037c0c526d_6
                            value_9 = local_t2p_l2126_883c1cfee5_0.get()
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
                                value_16 = local_t2p_l2128_b9cd7f34da_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2126_883c1cfee5_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2129_037c0c526d_6
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(value_24))
                                    value_26 = len(value_17.cells)
                                    value_17.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_17.capacity != value_25:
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
                            try:
                                value_27 = local_t2p_l2129_037c0c526d_6
                                value_28 = value_27 + 1.0
                                local_t2p_l2129_037c0c526d_6 = value_28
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
                value_29 = local_t2p_l2128_b9cd7f34da_5
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_30)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184203____2267902460 = False
def fn_t2p_rt_core_ts_t2p_top_184203____2267902460(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184203____2267902460"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184203____2267902460, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184203____2267902460:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184203____2267902460 = True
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
                value_3 = _Cell("__proto__")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get __proto__")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_objectPrototypeGet_233532_9b32077807), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("set __proto__")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380 = False
def fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185527____8f9f65e380 = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3 = False
def fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_188179____fee6d651a3 = True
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
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636), (state, ))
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

_linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60 = False
def fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60(state, local_t2p_l2310_c8dde78b63_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60"
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_205_c4cdefef60 = True
    with state._heap.frame(state, (local_t2p_l2310_c8dde78b63_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2310_c8dde78b63_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_4)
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

_linked_fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f = False
def fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f(state, local_t2p_l2321_3677a5889c_0, local_t2p_l2322_7ee6a8643f_1):
    "Generated function: fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f"
    global _linked_fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f = True
    with state._heap.frame(state, (local_t2p_l2321_3677a5889c_0, local_t2p_l2322_7ee6a8643f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2321_3677a5889c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2322_7ee6a8643f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_weakPut_205770____59a13192a1(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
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

_linked_fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647 = False
def fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647(state, local_t2p_l2325_789cbcde28_0, local_t2p_l2326_9b686c294e_1, local_t2p_l2327_98267f3242_2, local_t2p_l2328_da0195a850_3):
    "Generated function: fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647"
    global _linked_fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647 = True
    with state._heap.frame(state, (local_t2p_l2325_789cbcde28_0, local_t2p_l2326_9b686c294e_1, local_t2p_l2327_98267f3242_2, local_t2p_l2328_da0195a850_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2325_789cbcde28_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2327_98267f3242_2.get()
                if value_8:
                    value_9 = "WeakSet"
                else:
                    value_9 = "WeakMap"
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2328_da0195a850_3.get()
                if value_11:
                    value_12 = "delete"
                else:
                    value_12 = "has"
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e(state, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2329_8e6d2ee034_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2329_8e6d2ee034_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2326_9b686c294e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2330_255b5c6196_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2330_255b5c6196_19)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2331_76127f7e43_20 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2330_255b5c6196_19
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 == 6
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2328_da0195a850_3.get()
                        if value_25:
                            value_27 = local_t2p_l2329_8e6d2ee034_14
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2330_255b5c6196_19
                            if value_30.tag != 6:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            _stmt_stack[-1].append(value_31)
                            if not isinstance(value_29, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_29.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                            value_32 = id(value_31) in value_29.entries
                            if value_32:
                                del value_29.entries[id(value_31)]
                            value_26 = value_32
                        else:
                            value_33 = local_t2p_l2329_8e6d2ee034_14
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l2330_255b5c6196_19
                            if value_36.tag != 6:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            _stmt_stack[-1].append(value_37)
                            if not isinstance(value_35, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_35.check(state._heap, value_37, 1, "t2p: invalid weak-table handle")
                            value_38 = id(value_37) in value_35.entries
                            value_26 = value_38
                        local_t2p_l2331_76127f7e43_20 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2330_255b5c6196_19
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 == 5
                value_42 = value_41
                if value_41:
                    value_43 = local_t2p_l2330_255b5c6196_19
                    if value_43.tag != 5:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakSymbolEligible_203066_17be241f33(state, value_45)
                    value_42 = value_46
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l2328_da0195a850_3.get()
                        if value_47:
                            value_49 = local_t2p_l2329_8e6d2ee034_14
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l2330_255b5c6196_19
                            if value_52.tag != 5:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            _stmt_stack[-1].append(value_53)
                            if not isinstance(value_51, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                            value_54 = id(value_53) in value_51.entries
                            if value_54:
                                del value_51.entries[id(value_53)]
                            value_48 = value_54
                        else:
                            value_55 = local_t2p_l2329_8e6d2ee034_14
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2330_255b5c6196_19
                            if value_58.tag != 5:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            _stmt_stack[-1].append(value_59)
                            if not isinstance(value_57, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_57.check(state._heap, value_59, 1, "t2p: invalid weak-table handle")
                            value_60 = id(value_59) in value_57.entries
                            value_48 = value_60
                        local_t2p_l2331_76127f7e43_20 = value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l2331_76127f7e43_20
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mapValues_217620____5558cd233b = False
def fn_t2p_rt_core_ts_mapValues_217620____5558cd233b(state, local_t2p_l2441_ef1319cc27_0, local_t2p_l2442_d1de26613c_1):
    "Generated function: fn_t2p_rt_core_ts_mapValues_217620____5558cd233b"
    global _linked_fn_t2p_rt_core_ts_mapValues_217620____5558cd233b, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mapValues_217620____5558cd233b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mapValues_217620____5558cd233b = True
    with state._heap.frame(state, (local_t2p_l2441_ef1319cc27_0, local_t2p_l2442_d1de26613c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2441_ef1319cc27_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("values")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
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
                value_8 = local_t2p_l2441_ef1319cc27_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("map-values")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d = False
def fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d(state):
    "Generated function: fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d"
    global _linked_fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSetClass_220300____41169ef28d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Set")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setConstruct_215786____337c0f9b60), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l2467_37015ba4b4_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2467_37015ba4b4_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2467_37015ba4b4_10
                            value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("prototype")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l2468_49bea95f7b_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l2468_49bea95f7b_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l2468_49bea95f7b_16
                            value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                            value_20 = value_19 == 6
                            if value_20:
                                try:
                                    value_21 = None
                                    try:
                                        value_23 = local_t2p_l2468_49bea95f7b_16
                                        if value_23.tag != 6:
                                            raise PortableFault(1, None)
                                        value_24 = value_23._read(0)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_22 = value_25
                                    except PortableFault as value_26:
                                        value_21 = value_26
                                        value_22 = None
                                    if value_21 is not None:
                                        raise value_21
                                    value_22._cell(7).value = "Set"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2468_49bea95f7b_16
                                    if value_27.tag != 6:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("add")
                                    _stmt_stack[-1].append(value_30)
                                    def value_31():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_31()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5), (state, ))
                                    value_32 = _roots.keep(value_31())
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_29, value_30, value_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l2468_49bea95f7b_16
                                    if value_35.tag != 6:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("has")
                                    _stmt_stack[-1].append(value_38)
                                    def value_39():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_setHas_218086____3b84c1b84d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_39()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_setHas_218086____3b84c1b84d, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_setHas_218086____3b84c1b84d), (state, ))
                                    value_40 = _roots.keep(value_39())
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_37, value_38, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l2468_49bea95f7b_16
                                    if value_43.tag != 6:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("delete")
                                    _stmt_stack[-1].append(value_46)
                                    def value_47():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_setDelete_218242____25274dbecd(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_47()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setDelete_218242____25274dbecd, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setDelete_218242____25274dbecd), (state, ))
                                    value_48 = _roots.keep(value_47())
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_45, value_46, value_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l2468_49bea95f7b_16
                                    if value_51.tag != 6:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("clear")
                                    _stmt_stack[-1].append(value_54)
                                    def value_55():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_55()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_setClear_218402____8cbf15d0ef), (state, ))
                                    value_56 = _roots.keep(value_55())
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l2468_49bea95f7b_16
                                    if value_59.tag != 6:
                                        raise PortableFault(1, None)
                                    value_60 = value_59._read(0)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("forEach")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_63()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_61, value_62, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l2468_49bea95f7b_16
                                    if value_67.tag != 6:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("values")
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_69, value_70, value_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l2468_49bea95f7b_16
                                    if value_75.tag != 6:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("keys")
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setValues_219017____2abc53bf87), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_77, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l2468_49bea95f7b_16
                                    if value_83.tag != 6:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("size")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("get size")
                                    _stmt_stack[-1].append(value_87)
                                    def value_88():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_218539____93fd822e59(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_88()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_218539____93fd822e59, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_218539____93fd822e59), (state, ))
                                    value_89 = _roots.keep(value_88())
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_87, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(False)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_85, value_86, value_92, value_94, value_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l2468_49bea95f7b_16
                                    if value_97.tag != 6:
                                        raise PortableFault(1, None)
                                    value_98 = value_97._read(0)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("entries")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("entries")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_102)
                                    def value_103():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_setEntries_190658____6bcb370912(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_103()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_setEntries_190658____6bcb370912, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_setEntries_190658____6bcb370912), (state, ))
                                    value_104 = _roots.keep(value_103())
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_101, value_102, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(False)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(True)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(True)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_99, value_100, value_107, value_108, value_109, value_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_112 = local_t2p_l2468_49bea95f7b_16
                                    if value_112.tag != 6:
                                        raise PortableFault(1, None)
                                    value_113 = value_112._read(0)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("keys")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l2468_49bea95f7b_16
                                    value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("values")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_118, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(True)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(True)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_114, value_115, value_121, value_122, value_123, value_124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l2468_49bea95f7b_16
                                    if value_126.tag != 6:
                                        raise PortableFault(1, None)
                                    value_127 = value_126._read(0)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("iterator")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l2468_49bea95f7b_16
                                    value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("values")
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_134, value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(False)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(True)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(True)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_128, value_131, value_137, value_138, value_139, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l2468_49bea95f7b_16
                                    if value_142.tag != 6:
                                        raise PortableFault(1, None)
                                    value_143 = value_142._read(0)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("Set.prototype")
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_144, value_145)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_147 = local_t2p_l2467_37015ba4b4_10
                            value_148 = _storage._read_tag_37f69ecb266d05(value_147, _roots.operands[-1])
                            value_149 = value_148 == 6
                            if value_149:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l2467_37015ba4b4_10
                                    if value_150.tag != 6:
                                        raise PortableFault(1, None)
                                    value_151 = value_150._read(0)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell("Set")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_152, value_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l2467_37015ba4b4_10
                                    value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, value_157)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_159 = local_t2p_l2467_37015ba4b4_10
                            value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                            state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.value, value_160)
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
                value_161 = state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.get()
                value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                _roots.operands[0].append(value_162)
                return value_162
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

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, local_t2p_l2632_1064e526d8_0, local_t2p_l2633_f1f79225a8_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70"
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70 = True
    with state._heap.frame(state, (local_t2p_l2632_1064e526d8_0, local_t2p_l2633_f1f79225a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2633_f1f79225a8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2634_62fc095f2f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2634_62fc095f2f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2633_f1f79225a8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2635_bd99457d47_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2635_bd99457d47_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2634_62fc095f2f_8
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 != 6
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: primitive own-property descriptor boxing is not translated yet")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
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
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                value_23 = local_t2p_l2634_62fc095f2f_8
                if value_23.tag != 6:
                    raise PortableFault(1, None)
                value_24 = value_23._read(0)
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                _stmt_stack[-1].append(value_26)
                value_28 = _storage._read_tag_798546d244897c(value_26, _stmt_stack[-1])
                value_29 = value_28 == 1
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2634_62fc095f2f_8
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l2635_bd99457d47_15
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908(state, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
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
                value_37 = local_t2p_l2634_62fc095f2f_8
                if value_37.tag != 6:
                    raise PortableFault(1, None)
                value_38 = value_37._read(0)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2635_bd99457d47_15
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_39, value_42)
                local_t2p_l2636_043cf7a3dc_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_45)
                local_t2p_l2637_e1b25702c3_45 = value_45
                _roots.scopes[-1].append(local_t2p_l2637_e1b25702c3_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l2634_62fc095f2f_8
                if value_47.tag != 6:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
                value_51 = _storage._copy_798546d244897c(value_50, False)
                local_t2p_l2638_aeecc47dc1_51 = value_51
                _roots.scopes[-1].append(local_t2p_l2638_aeecc47dc1_51)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2638_aeecc47dc1_51
                value_55 = _storage._read_tag_798546d244897c(value_53, _stmt_stack[-1])
                value_56 = value_55 == 30
                value_57 = value_56
                if value_56:
                    value_58 = local_t2p_l2635_bd99457d47_15
                    value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                    value_60 = value_59 == 4
                    value_57 = value_60
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l2638_aeecc47dc1_51
                        if value_61.tag != 30:
                            raise PortableFault(1, None)
                        value_62 = value_61.cells[0].get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2635_bd99457d47_15
                        if value_64.tag != 4:
                            raise PortableFault(1, None)
                        value_65 = value_64._read(0)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_63, value_66)
                        local_t2p_l2639_5ac30c922b_67 = value_67
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l2639_5ac30c922b_67
                        value_70 = value_69 < 0.0
                        if value_70:
                            try:
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[0].append(value_71)
                                return value_71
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
                        value_72 = local_t2p_l2637_e1b25702c3_45
                        value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("value")
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l2638_aeecc47dc1_51
                        if value_76.tag != 30:
                            raise PortableFault(1, None)
                        value_77 = value_76.cells[0].get()
                        _stmt_stack[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l2639_5ac30c922b_67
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
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(True)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_74, value_75, value_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l2637_e1b25702c3_45
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("writable")
                        _stmt_stack[-1].append(value_91)
                        value_92 = True
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_90, value_91, value_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l2637_e1b25702c3_45
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_99)
                        value_100 = True
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_100,))
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_98, value_99, value_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l2637_e1b25702c3_45
                        value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("configurable")
                        _stmt_stack[-1].append(value_107)
                        value_108 = False
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_106, value_107, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_112 = local_t2p_l2637_e1b25702c3_45
                        value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                        _roots.operands[0].append(value_113)
                        return value_113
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
                value_114 = local_t2p_l2638_aeecc47dc1_51
                value_116 = _storage._read_tag_798546d244897c(value_114, _stmt_stack[-1])
                value_117 = value_116 == 3
                value_118 = value_117
                if value_117:
                    value_119 = local_t2p_l2635_bd99457d47_15
                    value_120 = _storage._read_tag_37f69ecb266d05(value_119, _roots.operands[-1])
                    value_121 = value_120 == 4
                    value_118 = value_121
                value_122 = value_118
                if value_118:
                    value_123 = local_t2p_l2635_bd99457d47_15
                    if value_123.tag != 4:
                        raise PortableFault(1, None)
                    value_124 = value_123._read(0)
                    value_125 = value_124 == "length"
                    value_126 = value_125
                    if not value_125:
                        value_127 = local_t2p_l2635_bd99457d47_15
                        if value_127.tag != 4:
                            raise PortableFault(1, None)
                        value_128 = value_127._read(0)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_129)
                        value_131 = value_130 >= 0.0
                        value_132 = value_131
                        if value_131:
                            value_133 = local_t2p_l2635_bd99457d47_15
                            if value_133.tag != 4:
                                raise PortableFault(1, None)
                            value_134 = value_133._read(0)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_135)
                            value_137 = local_t2p_l2638_aeecc47dc1_51
                            if value_137.tag != 3:
                                raise PortableFault(1, None)
                            value_138 = value_137.cells[0].get()
                            _stmt_stack[-1].append(value_138)
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            _stmt_stack[-1].append(value_139)
                            value_140 = len(value_139.cells)
                            value_141 = int(value_140) & ((1 << 64) - 1)
                            value_142 = float(value_141)
                            value_143 = value_136 < value_142
                            value_132 = value_143
                        value_144 = value_132
                        if value_132:
                            value_145 = local_t2p_l2638_aeecc47dc1_51
                            if value_145.tag != 3:
                                raise PortableFault(1, None)
                            value_146 = value_145.cells[1].get()
                            _stmt_stack[-1].append(value_146)
                            if value_146 is None:
                                raise PortableFault(1, None)
                            value_147 = value_146.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l2635_bd99457d47_15
                            if value_148.tag != 4:
                                raise PortableFault(1, None)
                            value_149 = value_148._read(0)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_150)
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
                            value_144 = value_154
                        value_126 = value_144
                    value_122 = value_126
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l2637_e1b25702c3_45
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell("value")
                        _stmt_stack[-1].append(value_158)
                        value_159 = local_t2p_l2635_bd99457d47_15
                        if value_159.tag != 4:
                            raise PortableFault(1, None)
                        value_160 = value_159._read(0)
                        value_161 = value_160 == "length"
                        if value_161:
                            value_163 = local_t2p_l2638_aeecc47dc1_51
                            if value_163.tag != 3:
                                raise PortableFault(1, None)
                            value_164 = value_163.cells[2].get()
                            _stmt_stack[-1].append(value_164)
                            if value_164 is None:
                                raise PortableFault(1, None)
                            value_165 = value_164.get()
                            _stmt_stack[-1].append(value_165)
                            value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                            value_167 = value_166
                            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_167,))
                            _stmt_stack[-1].append(value_168)
                            value_162 = value_168
                        else:
                            value_169 = local_t2p_l2638_aeecc47dc1_51
                            if value_169.tag != 3:
                                raise PortableFault(1, None)
                            value_170 = value_169.cells[0].get()
                            _stmt_stack[-1].append(value_170)
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l2635_bd99457d47_15
                            if value_172.tag != 4:
                                raise PortableFault(1, None)
                            value_173 = value_172._read(0)
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_174)
                            value_176 = value_175
                            if math.isnan(value_176):
                                value_176 = 0
                            elif math.isinf(value_176):
                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                            else:
                                value_176 = int(value_176)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            if value_177 < 0 or value_177 >= len(value_171.cells):
                                raise PortableFault(1, None)
                            value_178 = value_171.cells[value_177].get()
                            _stmt_stack[-1].append(value_178)
                            value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                            _stmt_stack[-1].append(value_179)
                            value_162 = value_179
                        value_180 = _Cell(value_162)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_157, value_158, value_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l2637_e1b25702c3_45
                        value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("writable")
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l2635_bd99457d47_15
                        if value_186.tag != 4:
                            raise PortableFault(1, None)
                        value_187 = value_186._read(0)
                        value_188 = value_187 == "length"
                        if value_188:
                            value_190 = local_t2p_l2638_aeecc47dc1_51
                            if value_190.tag != 3:
                                raise PortableFault(1, None)
                            value_191 = value_190.cells[2].get()
                            _stmt_stack[-1].append(value_191)
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191.get()
                            _stmt_stack[-1].append(value_192)
                            value_193 = (value_192._fields[4].get() if value_192._addressed & (1 << 4) else value_192._fields[4])
                            value_189 = value_193
                        else:
                            value_194 = local_t2p_l2638_aeecc47dc1_51
                            if value_194.tag != 3:
                                raise PortableFault(1, None)
                            value_195 = value_194.cells[2].get()
                            _stmt_stack[-1].append(value_195)
                            if value_195 is None:
                                raise PortableFault(1, None)
                            value_196 = value_195.get()
                            _stmt_stack[-1].append(value_196)
                            value_197 = (value_196._fields[2].get() if value_196._addressed & (1 << 2) else value_196._fields[2])
                            value_198 = not (value_197)
                            value_189 = value_198
                        value_199 = value_189
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_199,))
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_184, value_185, value_201)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l2637_e1b25702c3_45
                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l2635_bd99457d47_15
                        if value_207.tag != 4:
                            raise PortableFault(1, None)
                        value_208 = value_207._read(0)
                        value_209 = value_208 != "length"
                        value_210 = value_209
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_210,))
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_205, value_206, value_212)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_214 = local_t2p_l2637_e1b25702c3_45
                        value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("configurable")
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l2635_bd99457d47_15
                        if value_218.tag != 4:
                            raise PortableFault(1, None)
                        value_219 = value_218._read(0)
                        value_220 = value_219 != "length"
                        value_221 = value_220
                        if value_220:
                            value_222 = local_t2p_l2638_aeecc47dc1_51
                            if value_222.tag != 3:
                                raise PortableFault(1, None)
                            value_223 = value_222.cells[2].get()
                            _stmt_stack[-1].append(value_223)
                            if value_223 is None:
                                raise PortableFault(1, None)
                            value_224 = value_223.get()
                            _stmt_stack[-1].append(value_224)
                            value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
                            value_226 = not (value_225)
                            value_221 = value_226
                        value_227 = value_221
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_227,))
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_216, value_217, value_229)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_231 = local_t2p_l2637_e1b25702c3_45
                        value_232 = _storage._copy_37f69ecb266d05(value_231, False)
                        _roots.operands[0].append(value_232)
                        return value_232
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
                value_233 = local_t2p_l2636_043cf7a3dc_43
                value_234 = value_233 < 0.0
                if value_234:
                    try:
                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_235)
                        return value_235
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
                value_236 = local_t2p_l2634_62fc095f2f_8
                if value_236.tag != 6:
                    raise PortableFault(1, None)
                value_237 = value_236._read(0)
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237.get()
                value_239 = (value_238._fields[3].get() if value_238._addressed & (1 << 3) else value_238._fields[3])
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239.get()
                value_241 = local_t2p_l2636_043cf7a3dc_43
                value_242 = value_241
                if math.isnan(value_242):
                    value_242 = 0
                elif math.isinf(value_242):
                    value_242 = ((1 << 64) - 1) if value_242 > 0 else 0
                else:
                    value_242 = int(value_242)
                value_243 = int(value_242) & ((1 << 64) - 1)
                if value_243 < 0 or value_243 >= len(value_240.cells):
                    raise PortableFault(1, None)
                value_244 = value_240.cells[value_243].get()
                local_t2p_l2640_114ba95d4a_244 = value_244
                _roots.scopes[-1].append(local_t2p_l2640_114ba95d4a_244)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_246 = local_t2p_l2634_62fc095f2f_8
                if value_246.tag != 6:
                    raise PortableFault(1, None)
                value_247 = value_246._read(0)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = local_t2p_l2640_114ba95d4a_244
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1(state, value_248, value_250)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_252 = local_t2p_l2640_114ba95d4a_244
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252.get()
                _stmt_stack[-1].append(value_253)
                value_254 = (value_253._fields[8].get() if value_253._addressed & (1 << 8) else value_253._fields[8])
                value_255 = value_254 != ""
                if value_255:
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l2640_114ba95d4a_244
                        if value_256 is None:
                            raise PortableFault(1, None)
                        value_257 = value_256.get()
                        _stmt_stack[-1].append(value_257)
                        value_258 = (value_257._fields[8].get() if value_257._addressed & (1 << 8) else value_257._fields[8])
                        value_259 = "t2p: " + value_258
                        value_260 = value_259 + " needs its original builtin descriptor protocol"
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        _roots.operands[0].append(value_262)
                        return value_262
                    except (_Return, _Thrown) as _stmt_error:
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
                value_263 = local_t2p_l2640_114ba95d4a_244
                if value_263 is None:
                    raise PortableFault(1, None)
                value_264 = value_263.get()
                _stmt_stack[-1].append(value_264)
                value_265 = (value_264._fields[4].get() if value_264._addressed & (1 << 4) else value_264._fields[4])
                if value_265:
                    _stmt_stack.append([])
                    try:
                        value_266 = local_t2p_l2637_e1b25702c3_45
                        value_267 = _storage._copy_37f69ecb266d05(value_266, False)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("get")
                        _stmt_stack[-1].append(value_269)
                        value_270 = local_t2p_l2640_114ba95d4a_244
                        if value_270 is None:
                            raise PortableFault(1, None)
                        value_271 = value_270.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = (value_271._fields[2].get() if value_271._addressed & (1 << 2) else value_271._fields[2])
                        _stmt_stack[-1].append(value_272)
                        value_273 = _storage._copy_37f69ecb266d05(value_272, False)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_268, value_269, value_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_276 = local_t2p_l2637_e1b25702c3_45
                        value_277 = _storage._copy_37f69ecb266d05(value_276, False)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell("set")
                        _stmt_stack[-1].append(value_279)
                        value_280 = local_t2p_l2640_114ba95d4a_244
                        if value_280 is None:
                            raise PortableFault(1, None)
                        value_281 = value_280.get()
                        _stmt_stack[-1].append(value_281)
                        value_282 = (value_281._fields[3].get() if value_281._addressed & (1 << 3) else value_281._fields[3])
                        _stmt_stack[-1].append(value_282)
                        value_283 = _storage._copy_37f69ecb266d05(value_282, False)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_278, value_279, value_284)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_286 = local_t2p_l2637_e1b25702c3_45
                        value_287 = _storage._copy_37f69ecb266d05(value_286, False)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("value")
                        _stmt_stack[-1].append(value_289)
                        value_290 = local_t2p_l2634_62fc095f2f_8
                        if value_290.tag != 6:
                            raise PortableFault(1, None)
                        value_291 = value_290._read(0)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = local_t2p_l2640_114ba95d4a_244
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, value_292, value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_288, value_289, value_296)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_298 = local_t2p_l2637_e1b25702c3_45
                        value_299 = _storage._copy_37f69ecb266d05(value_298, False)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("writable")
                        _stmt_stack[-1].append(value_301)
                        value_302 = local_t2p_l2640_114ba95d4a_244
                        if value_302 is None:
                            raise PortableFault(1, None)
                        value_303 = value_302.get()
                        _stmt_stack[-1].append(value_303)
                        value_304 = (value_303._fields[6].get() if value_303._addressed & (1 << 6) else value_303._fields[6])
                        value_305 = value_304
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_305,))
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_300, value_301, value_307)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_309 = local_t2p_l2637_e1b25702c3_45
                value_310 = _storage._copy_37f69ecb266d05(value_309, False)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell("enumerable")
                _stmt_stack[-1].append(value_312)
                value_313 = local_t2p_l2640_114ba95d4a_244
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313.get()
                _stmt_stack[-1].append(value_314)
                value_315 = (value_314._fields[5].get() if value_314._addressed & (1 << 5) else value_314._fields[5])
                value_316 = value_315
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_316,))
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_311, value_312, value_318)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_320 = local_t2p_l2637_e1b25702c3_45
                value_321 = _storage._copy_37f69ecb266d05(value_320, False)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell("configurable")
                _stmt_stack[-1].append(value_323)
                value_324 = local_t2p_l2640_114ba95d4a_244
                if value_324 is None:
                    raise PortableFault(1, None)
                value_325 = value_324.get()
                _stmt_stack[-1].append(value_325)
                value_326 = (value_325._fields[7].get() if value_325._addressed & (1 << 7) else value_325._fields[7])
                value_327 = value_326
                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_327,))
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_322, value_323, value_329)
            except (_Return, _Thrown) as _stmt_error:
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
                value_331 = local_t2p_l2637_e1b25702c3_45
                value_332 = _storage._copy_37f69ecb266d05(value_331, False)
                _roots.operands[0].append(value_332)
                return value_332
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

_linked_fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4 = False
def fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4(state, local_t2p_l2678_e604e47136_0, local_t2p_l2679_6bc98fd03f_1):
    "Generated function: fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4"
    global _linked_fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectKeys_247446____5352ef34f4 = True
    with state._heap.frame(state, (local_t2p_l2678_e604e47136_0, local_t2p_l2679_6bc98fd03f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2679_6bc98fd03f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2680_bff87c0e41_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2680_bff87c0e41_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2680_bff87c0e41_8
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2681_1849d71306_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2681_1849d71306_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = _Vector([], 0)
                        local_t2p_l2682_caff49f910_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l2682_caff49f910_15)
                    value_18 = value_17
                local_t2p_l2683_2c4d508d0a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2683_2c4d508d0a_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2684_a256f8fb03_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l2684_a256f8fb03_19
                            value_22 = local_t2p_l2681_1849d71306_13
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
                                value_29 = local_t2p_l2680_bff87c0e41_8
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2681_1849d71306_13
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l2684_a256f8fb03_19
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
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41(state, value_31, value_38, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l2683_2c4d508d0a_18
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l2681_1849d71306_13
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2684_a256f8fb03_19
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
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = value_42.capacity
                                        try:
                                            value_42.cells.append(_Cell(value_50))
                                            value_52 = len(value_42.cells)
                                            value_42.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                            if value_42.capacity != value_51:
                                                value_42.owner = object()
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
                                value_53 = local_t2p_l2684_a256f8fb03_19
                                value_54 = value_53 + 1.0
                                local_t2p_l2684_a256f8fb03_19 = value_54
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
                value_55 = local_t2p_l2683_2c4d508d0a_18
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_56)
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

_linked_fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05 = False
def fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05(state):
    "Generated function: fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05"
    global _linked_fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsMathGlobal_275210____7170b12d05 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l2960_92b5eae8dd_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l2960_92b5eae8dd_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l2960_92b5eae8dd_4
                            value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                            value_8 = value_7 == 6
                            if value_8:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l2960_92b5eae8dd_4
                                    if value_9.tag != 6:
                                        raise PortableFault(1, None)
                                    value_10 = value_9._read(0)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell("floor")
                                    _stmt_stack[-1].append(value_12)
                                    def value_13():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_13()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3), (state, ))
                                    value_14 = _roots.keep(value_13())
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_11, value_12, value_15)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l2960_92b5eae8dd_4
                                    if value_17.tag != 6:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("ceil")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l2960_92b5eae8dd_4
                                    if value_25.tag != 6:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("round")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mathRound_272652____666e349534(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mathRound_272652____666e349534, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mathRound_272652____666e349534), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l2960_92b5eae8dd_4
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("trunc")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l2960_92b5eae8dd_4
                                    if value_41.tag != 6:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("abs")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mathAbs_272918____839dbe9cdf), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l2960_92b5eae8dd_4
                                    if value_49.tag != 6:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("sign")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l2960_92b5eae8dd_4
                                    if value_57.tag != 6:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("clz32")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l2960_92b5eae8dd_4
                                    if value_65.tag != 6:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("max")
                                    _stmt_stack[-1].append(value_68)
                                    def value_69():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathMax_274028____f38dac756d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_69()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathMax_274028____f38dac756d, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathMax_274028____f38dac756d), (state, ))
                                    value_70 = _roots.keep(value_69())
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_67, value_68, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2960_92b5eae8dd_4
                                    if value_73.tag != 6:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("min")
                                    _stmt_stack[-1].append(value_76)
                                    def value_77():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_77()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathMin_274374____41dd0a3119), (state, ))
                                    value_78 = _roots.keep(value_77())
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_75, value_76, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l2960_92b5eae8dd_4
                                    if value_81.tag != 6:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("sqrt")
                                    _stmt_stack[-1].append(value_84)
                                    def value_85():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_85()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6), (state, ))
                                    value_86 = _roots.keep(value_85())
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_83, value_84, value_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l2960_92b5eae8dd_4
                                    if value_89.tag != 6:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._read(0)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("pow")
                                    _stmt_stack[-1].append(value_92)
                                    def value_93():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathPow_274845____c377df817e(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_93()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathPow_274845____c377df817e, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathPow_274845____c377df817e), (state, ))
                                    value_94 = _roots.keep(value_93())
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_91, value_92, value_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l2960_92b5eae8dd_4
                                    if value_97.tag != 6:
                                        raise PortableFault(1, None)
                                    value_98 = value_97._read(0)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("log")
                                    _stmt_stack[-1].append(value_100)
                                    def value_101():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_101()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_mathLog_274974____bdfe55cd46), (state, ))
                                    value_102 = _roots.keep(value_101())
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_99, value_100, value_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l2960_92b5eae8dd_4
                                    if value_105.tag != 6:
                                        raise PortableFault(1, None)
                                    value_106 = value_105._read(0)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("random")
                                    _stmt_stack[-1].append(value_108)
                                    def value_109():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathRandom_275103____d62c800619(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_109()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathRandom_275103____d62c800619, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mathRandom_275103____d62c800619), (state, ))
                                    value_110 = _roots.keep(value_109())
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_107, value_108, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l2960_92b5eae8dd_4
                                    if value_113.tag != 6:
                                        raise PortableFault(1, None)
                                    value_114 = value_113._read(0)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell("PI")
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = 3.141592653589793
                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_117,))
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(False)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_115, value_116, value_119, value_120, value_121, value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l2960_92b5eae8dd_4
                                    if value_124.tag != 6:
                                        raise PortableFault(1, None)
                                    value_125 = value_124._read(0)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell("E")
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = 2.718281828459045
                                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_128,))
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(False)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(False)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(False)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_126, value_127, value_130, value_131, value_132, value_133)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_135 = local_t2p_l2960_92b5eae8dd_4
                            value_136 = _storage._read_tag_37f69ecb266d05(value_135, _roots.operands[-1])
                            value_137 = value_136 == 6
                            if value_137:
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l2960_92b5eae8dd_4
                                    if value_138.tag != 6:
                                        raise PortableFault(1, None)
                                    value_139 = value_138._read(0)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("Math")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_140, value_141)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_143 = local_t2p_l2960_92b5eae8dd_4
                            value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                            state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2.value, value_144)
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
                value_145 = state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2.get()
                value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                _roots.operands[0].append(value_146)
                return value_146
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

_linked_fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b = False
def fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b(state, local_t2p_l2964_14861fe307_0, local_t2p_l2965_732eec0d1f_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b"
    global _linked_fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b = True
    with state._heap.frame(state, (local_t2p_l2964_14861fe307_0, local_t2p_l2965_732eec0d1f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2964_14861fe307_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                if value_5:
                    try:
                        value_6 = local_t2p_l2964_14861fe307_0.get()
                        if value_6.tag != 3:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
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
                value_8 = local_t2p_l2964_14861fe307_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l2964_14861fe307_0.get()
                            if value_11.tag != 6:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                            value_15 = _storage._copy_798546d244897c(value_14, False)
                            local_t2p_l2966_87a1a1fcc1_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2966_87a1a1fcc1_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l2966_87a1a1fcc1_15
                            value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                            value_20 = value_19 == 21
                            value_21 = value_20
                            if value_20:
                                value_22 = local_t2p_l2966_87a1a1fcc1_15
                                if value_22.tag != 21:
                                    raise PortableFault(1, None)
                                value_23 = value_22.cells[0].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                                value_25 = value_24 == 3
                                value_21 = value_25
                            if value_21:
                                try:
                                    value_26 = local_t2p_l2966_87a1a1fcc1_15
                                    if value_26.tag != 21:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.cells[0].get()
                                    if value_27.tag != 3:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2965_732eec0d1f_1.get()
                value_30 = "Number.prototype." + value_29
                value_31 = value_30 + " requires that 'this' be a Number"
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_32)
                _stmt_stack[-1].append(value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009 = False
def fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009"
    global _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.get()
                if value_1:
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
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3084_f685f97cf2_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3084_f685f97cf2_2
                            value_5 = state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l3084_f685f97cf2_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.invoke()
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l3084_f685f97cf2_2
                                value_20 = value_19 + 1.0
                                local_t2p_l3084_f685f97cf2_2 = value_20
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6 = False
def fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea(state)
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

_linked_fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794 = False
def fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794(state):
    "Generated function: fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794"
    global _linked_fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64 = False
def fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_185257_done___ini_0d3f2cdc64 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e = False
def fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b = False
def fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_185999____1c4b24973f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a = False
def fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75(state)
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

_linked_fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57 = False
def fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57(state):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57"
    global _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1 = False
def fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1(state):
    "Generated function: fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1"
    global _linked_fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_realmExitInstalled_289041_678d463c44(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmExitInstalled_289041_678d463c44"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_regExpHooks_111516___init_6439d3ad9e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_184466_done___ini_379d1dd575(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_184983_done___ini_07ee575d41(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_185157_done___ini_3d7c09995a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_188126_done___ini_fcbf9eaf78(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_realmJobs_288823___initia_33abd4a919(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_realmHostRun_289072___ini_27dea6947a(state)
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
