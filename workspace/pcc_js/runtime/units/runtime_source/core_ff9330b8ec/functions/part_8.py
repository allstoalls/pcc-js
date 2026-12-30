# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78 = False
def fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78"
    global _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l35_b2aa569bbd_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l36_817f2a98e4_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(3).value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l35_b2aa569bbd_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9._empty_0
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472 = False
def fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1):
    "Generated function: fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472"
    global _linked_fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472 = True
    with state._heap.frame(state, (local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l293_f687b2b006_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l293_f687b2b006_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l294_45012bf809_1.get()
                        value_9 = value_8
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l293_f687b2b006_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_7, value_11, value_13)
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
                value_15 = local_t2p_l293_f687b2b006_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l294_45012bf809_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_20)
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

_linked_fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72 = False
def fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72"
    global _linked_fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72 = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l420_2323411c5e_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_1ace6f09ebc9cd(value_5, False)
                local_t2p_l422_e0d8907585_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l422_e0d8907585_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_1ace6f09ebc9cd(value_8, _roots.operands[-1])
                value_10 = value_9 != 3
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: missing array resize storage")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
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
                    try:
                        value_13 = -(1.0)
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
            try:
                value_14 = -(1.0)
                local_t2p_l423_fc274b76e1_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l421_8683cd7679_1.get()
                value_17 = local_t2p_l422_e0d8907585_6.get()
                _stmt_stack[-1].append(value_17)
                if value_17.tag != 3:
                    raise PortableFault(1, None)
                value_18 = value_17.cells[2].get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = value_16 < value_20
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l422_e0d8907585_6.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22.tag != 3:
                            raise PortableFault(1, None)
                        value_23 = value_22.cells[2].get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                        if value_25:
                            with _roots.heap.statement_context:
                                try:
                                    value_26 = local_t2p_l421_8683cd7679_1.get()
                                    local_t2p_l424_7b20a309d4_26 = value_26
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_28 = local_t2p_l424_7b20a309d4_26
                                            value_29 = local_t2p_l422_e0d8907585_6.get()
                                            if value_29.tag != 3:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.cells[0].get()
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = len(value_31.cells)
                                            value_33 = int(value_32) & ((1 << 64) - 1)
                                            value_34 = float(value_33)
                                            value_35 = value_28 < value_34
                                            value_36 = value_35
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_36:
                                            break
                                        try:
                                            def value_37():
                                                nonlocal local_t2p_l423_fc274b76e1_14, local_t2p_l424_7b20a309d4_26
                                                with _roots.heap.statement_context:
                                                    value_38 = local_t2p_l422_e0d8907585_6.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    if value_38.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_39 = value_38.cells[1].get()
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l424_7b20a309d4_26
                                                    value_42 = value_41
                                                    if math.isnan(value_42):
                                                        value_42 = 0
                                                    elif math.isinf(value_42):
                                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                                    else:
                                                        value_42 = int(value_42)
                                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                                    if value_43 < 0 or value_43 >= len(value_40.cells):
                                                        raise PortableFault(1, None)
                                                    value_44 = value_40.cells[value_43].get()
                                                    if value_44:
                                                        try:
                                                            value_45 = local_t2p_l424_7b20a309d4_26
                                                            local_t2p_l423_fc274b76e1_14 = value_45
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_37()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_46():
                                                nonlocal local_t2p_l423_fc274b76e1_14, local_t2p_l424_7b20a309d4_26
                                                try:
                                                    value_47 = local_t2p_l424_7b20a309d4_26
                                                    value_48 = value_47 + 1.0
                                                    local_t2p_l424_7b20a309d4_26 = value_48
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_46()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l425_ecf64a3b95_48 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_50 = local_t2p_l425_ecf64a3b95_48
                                    value_51 = local_t2p_l420_2323411c5e_0.get()
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = len(value_54.cells)
                                    value_56 = int(value_55) & ((1 << 64) - 1)
                                    value_57 = float(value_56)
                                    value_58 = value_50 < value_57
                                    value_59 = value_58
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_59:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_60 = local_t2p_l420_2323411c5e_0.get()
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            value_64 = local_t2p_l425_ecf64a3b95_48
                                            value_65 = value_64
                                            if math.isnan(value_65):
                                                value_65 = 0
                                            elif math.isinf(value_65):
                                                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                            else:
                                                value_65 = int(value_65)
                                            value_66 = int(value_65) & ((1 << 64) - 1)
                                            if value_66 < 0 or value_66 >= len(value_63.cells):
                                                raise PortableFault(1, None)
                                            value_67 = value_63.cells[value_66].get()
                                            local_t2p_l426_7af04a8f4d_67 = value_67
                                            _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_67)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_69 = local_t2p_l426_7af04a8f4d_67
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = value_71.tag
                                            value_73 = value_72 == 4
                                            if value_73:
                                                value_75 = local_t2p_l426_7af04a8f4d_67
                                                if value_75 is None:
                                                    raise PortableFault(1, None)
                                                value_76 = value_75.get()
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                _stmt_stack[-1].append(value_77)
                                                if value_77.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_78 = value_77._read(0)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_79)
                                                value_74 = value_80
                                            else:
                                                value_81 = -(1.0)
                                                value_74 = value_81
                                            local_t2p_l427_7597dba74e_81 = value_74
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_83 = local_t2p_l427_7597dba74e_81
                                            value_84 = local_t2p_l421_8683cd7679_1.get()
                                            value_85 = value_83 >= value_84
                                            value_86 = value_85
                                            if value_85:
                                                value_87 = local_t2p_l426_7af04a8f4d_67
                                                if value_87 is None:
                                                    raise PortableFault(1, None)
                                                value_88 = value_87.get()
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = (value_88._fields[7].get() if value_88._addressed & (1 << 7) else value_88._fields[7])
                                                value_90 = not (value_89)
                                                value_86 = value_90
                                            value_91 = value_86
                                            if value_86:
                                                value_92 = local_t2p_l427_7597dba74e_81
                                                value_93 = local_t2p_l423_fc274b76e1_14
                                                value_94 = value_92 > value_93
                                                value_91 = value_94
                                            if value_91:
                                                def value_95():
                                                    nonlocal local_t2p_l423_fc274b76e1_14, local_t2p_l425_ecf64a3b95_48, local_t2p_l427_7597dba74e_81
                                                    try:
                                                        value_96 = local_t2p_l427_7597dba74e_81
                                                        local_t2p_l423_fc274b76e1_14 = value_96
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_95()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_97 = local_t2p_l425_ecf64a3b95_48
                                        value_98 = value_97 + 1.0
                                        local_t2p_l425_ecf64a3b95_48 = value_98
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
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l423_fc274b76e1_14
                value_100 = value_99 < 0.0
                if value_100:
                    value_102 = local_t2p_l421_8683cd7679_1.get()
                    value_101 = value_102
                else:
                    value_103 = local_t2p_l423_fc274b76e1_14
                    value_104 = value_103 + 1.0
                    value_101 = value_104
                local_t2p_l428_bb839307d8_104 = value_101
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l428_bb839307d8_104
                value_107 = local_t2p_l422_e0d8907585_6.get()
                _stmt_stack[-1].append(value_107)
                if value_107.tag != 3:
                    raise PortableFault(1, None)
                value_108 = value_107.cells[2].get()
                _stmt_stack[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _stmt_stack[-1].append(value_109)
                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                value_111 = value_106 > value_110
                if value_111:
                    try:
                        value_112 = None
                        try:
                            value_114 = local_t2p_l422_e0d8907585_6.get()
                            if value_114.tag != 3:
                                raise PortableFault(1, None)
                            value_115 = value_114.cells[2].get()
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_113 = value_116
                        except PortableFault as value_117:
                            value_112 = value_117
                            value_113 = None
                        if value_112 is not None:
                            raise value_112
                        value_113._cell(1).value = False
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
                while True:
                    try:
                        value_118 = local_t2p_l422_e0d8907585_6.get()
                        if value_118.tag != 3:
                            raise PortableFault(1, None)
                        value_119 = value_118.cells[0].get()
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119.get()
                        value_121 = len(value_120.cells)
                        value_122 = int(value_121) & ((1 << 64) - 1)
                        value_123 = float(value_122)
                        value_124 = local_t2p_l428_bb839307d8_104
                        value_125 = value_123 > value_124
                        value_126 = value_125
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_126:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l422_e0d8907585_6.get()
                            _stmt_stack[-1].append(value_127)
                            if value_127.tag != 3:
                                raise PortableFault(1, None)
                            value_128 = value_127.cells[0].get()
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = len(value_129.cells)
                            value_131 = int(value_130) & ((1 << 64) - 1)
                            value_132 = value_131 > 0
                            if value_132:
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l422_e0d8907585_6.get()
                                    _stmt_stack[-1].append(value_133)
                                    if value_133.tag != 3:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.cells[0].get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l422_e0d8907585_6.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135.tag != 3:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.cells[0].get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = len(value_137.cells)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    value_140 = value_139 - 1
                                    value_141 = int(value_140) & ((1 << 64) - 1)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_134.get()
                                    _stmt_stack[-1].append(value_142)
                                    if value_141 < 0 or value_141 > len(value_142.cells):
                                        raise PortableFault(1, None)
                                    for value_143 in value_142.cells[value_141:]:
                                        value_143.clear()
                                    del value_142.cells[value_141:]
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_144 = local_t2p_l422_e0d8907585_6.get()
                            _stmt_stack[-1].append(value_144)
                            if value_144.tag != 3:
                                raise PortableFault(1, None)
                            value_145 = value_144.cells[1].get()
                            _stmt_stack[-1].append(value_145)
                            if value_145 is None:
                                raise PortableFault(1, None)
                            value_146 = value_145.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = len(value_146.cells)
                            value_148 = int(value_147) & ((1 << 64) - 1)
                            value_149 = value_148 > 0
                            if value_149:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l422_e0d8907585_6.get()
                                    _stmt_stack[-1].append(value_150)
                                    if value_150.tag != 3:
                                        raise PortableFault(1, None)
                                    value_151 = value_150.cells[1].get()
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = local_t2p_l422_e0d8907585_6.get()
                                    _stmt_stack[-1].append(value_152)
                                    if value_152.tag != 3:
                                        raise PortableFault(1, None)
                                    value_153 = value_152.cells[1].get()
                                    _stmt_stack[-1].append(value_153)
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = len(value_154.cells)
                                    value_156 = int(value_155) & ((1 << 64) - 1)
                                    value_157 = value_156 - 1
                                    value_158 = int(value_157) & ((1 << 64) - 1)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_151.get()
                                    _stmt_stack[-1].append(value_159)
                                    if value_158 < 0 or value_158 > len(value_159.cells):
                                        raise PortableFault(1, None)
                                    for value_160 in value_159.cells[value_158:]:
                                        value_160.clear()
                                    del value_159.cells[value_158:]
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_161 = _Vector([], 0)
                        local_t2p_l429_566fb868c4_161 = _roots.bind(_Cell(value_161))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = _roots.keep(local_t2p_l429_566fb868c4_161)
                    value_164 = value_163
                local_t2p_l430_688a88d892_164 = _roots.bind(_Cell(value_164))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l431_a3c7a6ae7b_165 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_167 = local_t2p_l431_a3c7a6ae7b_165
                            value_168 = local_t2p_l420_2323411c5e_0.get()
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168.get()
                            value_170 = (value_169._fields[3].get() if value_169._addressed & (1 << 3) else value_169._fields[3])
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            value_172 = len(value_171.cells)
                            value_173 = int(value_172) & ((1 << 64) - 1)
                            value_174 = float(value_173)
                            value_175 = value_167 < value_174
                            value_176 = value_175
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_176:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_177 = local_t2p_l420_2323411c5e_0.get()
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    value_179 = (value_178._fields[3].get() if value_178._addressed & (1 << 3) else value_178._fields[3])
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_181 = local_t2p_l431_a3c7a6ae7b_165
                                    value_182 = value_181
                                    if math.isnan(value_182):
                                        value_182 = 0
                                    elif math.isinf(value_182):
                                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                    else:
                                        value_182 = int(value_182)
                                    value_183 = int(value_182) & ((1 << 64) - 1)
                                    if value_183 < 0 or value_183 >= len(value_180.cells):
                                        raise PortableFault(1, None)
                                    value_184 = value_180.cells[value_183].get()
                                    local_t2p_l432_a407c87dff_184 = _roots.bind(_Cell(value_184))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l432_a407c87dff_184.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = value_188.tag
                                    value_190 = value_189 == 4
                                    if value_190:
                                        value_192 = local_t2p_l432_a407c87dff_184.get()
                                        _stmt_stack[-1].append(value_192)
                                        if value_192 is None:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                                        _stmt_stack[-1].append(value_194)
                                        if value_194.tag != 4:
                                            raise PortableFault(1, None)
                                        value_195 = value_194._read(0)
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_196)
                                        value_191 = value_197
                                    else:
                                        value_198 = -(1.0)
                                        value_191 = value_198
                                    local_t2p_l433_9754cc4ce1_198 = value_191
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_200 = local_t2p_l433_9754cc4ce1_198
                                    value_201 = value_200 < 0.0
                                    value_202 = value_201
                                    if not value_201:
                                        value_203 = local_t2p_l433_9754cc4ce1_198
                                        value_204 = local_t2p_l428_bb839307d8_104
                                        value_205 = value_203 < value_204
                                        value_202 = value_205
                                    if value_202:
                                        def value_206():
                                            nonlocal local_t2p_l423_fc274b76e1_14, local_t2p_l428_bb839307d8_104, local_t2p_l431_a3c7a6ae7b_165, local_t2p_l433_9754cc4ce1_198
                                            with _roots.heap.statement_context:
                                                value_207 = local_t2p_l430_688a88d892_164.get()
                                                _stmt_stack[-1].append(value_207)
                                                if value_207 is None:
                                                    raise PortableFault(1, None)
                                                value_208 = value_207.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = local_t2p_l432_a407c87dff_184.get()
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = value_208.capacity
                                                try:
                                                    value_208.cells.append(_Cell(value_209))
                                                    value_211 = len(value_208.cells)
                                                    value_208.capacity = value_210 if value_211 <= value_210 else max(value_211, max(1, value_210 * 2))
                                                    if value_208.capacity != value_210:
                                                        value_208.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_206()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_212 = local_t2p_l431_a3c7a6ae7b_165
                                value_213 = value_212 + 1.0
                                local_t2p_l431_a3c7a6ae7b_165 = value_213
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
                value_214 = local_t2p_l420_2323411c5e_0.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = local_t2p_l430_688a88d892_164.get()
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_215, value_217)
            except (_Return, _Thrown) as _stmt_error:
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
                value_219 = None
                try:
                    value_221 = local_t2p_l422_e0d8907585_6.get()
                    if value_221.tag != 3:
                        raise PortableFault(1, None)
                    value_222 = value_221.cells[2].get()
                    if value_222 is None:
                        raise PortableFault(1, None)
                    value_223 = value_222.get()
                    value_220 = value_223
                except PortableFault as value_224:
                    value_219 = value_224
                    value_220 = None
                value_225 = local_t2p_l428_bb839307d8_104
                if value_219 is not None:
                    raise value_219
                value_220._cell(0).value = value_225
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_226 = local_t2p_l423_fc274b76e1_14
                return value_226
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0 = False
def fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0(state, local_t2p_l484_6f79ce13b2_0, local_t2p_l485_5c45851d91_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6524_3d70d4afa0 = True
    with state._heap.frame(state, (local_t2p_l484_6f79ce13b2_0, local_t2p_l485_5c45851d91_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l485_5c45851d91_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l486_cac44bebe9_5 = value_5
                _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l486_cac44bebe9_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_8, value_9)
                local_t2p_l487_b0a398fc1c_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = local_t2p_l487_b0a398fc1c_10
                        value_13 = value_12 >= 0.0
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l484_6f79ce13b2_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l486_cac44bebe9_5
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l487_b0a398fc1c_10
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_18, value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5(state, value_16, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l486_cac44bebe9_5
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l487_b0a398fc1c_10
                            value_27 = value_26 + 1.0
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_25, value_28)
                            local_t2p_l487_b0a398fc1c_10 = value_29
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4 = False
def fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4"
    global _linked_fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4, unit_232313f05355, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4 = True
    with state._heap.frame(state, (local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l504_6040cb87d3_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l505_c54c4e8bce_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(4, [value_8, value_10])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = value_13
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_14,))
                _stmt_stack[-1].append(value_15)
                local_t2p_l506_edb8dfdf9f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l506_edb8dfdf9f_15
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("name")
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l504_6040cb87d3_0.get()
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_19, value_20, value_24, value_25, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l506_edb8dfdf9f_15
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

_linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756 = False
def fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756(state, local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3):
    "Generated function: fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756"
    global _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756 = True
    with state._heap.frame(state, (local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, local_t2p_l555_dfdcbc3755_2, local_t2p_l556_15b400df29_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l553_2a47907632_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l554_0f472eb6b2_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l555_dfdcbc3755_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l556_15b400df29_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_core_ts_t2p_static_fn_73192____a2e41e54e4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = value_16.clone() if value_16 is not None else None
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(fn_t2p_rt_core_ts_t2p_static_fn_73192____a2e41e54e4, invoke, clone, state._function_code(fn_t2p_rt_core_ts_t2p_static_fn_73192____a2e41e54e4), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l557_e2803761bd_21 = value_21
                _roots.scopes[-1].append(local_t2p_l557_e2803761bd_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l557_e2803761bd_21
                value_24 = value_23.tag
                value_25 = value_24 == 7
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l557_e2803761bd_21
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_27 = value_30
                        except PortableFault as value_31:
                            value_26 = value_31
                            value_27 = None
                        value_32 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(0).value = value_34
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_35 = local_t2p_l557_e2803761bd_21
                _roots.operands[0].append(value_35)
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

_linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655 = False
def fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655(state, local_t2p_l585_ac66cdd81c_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655"
    global _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_a0b7d1e655 = True
    with state._heap.frame(state, (local_t2p_l585_ac66cdd81c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l585_ac66cdd81c_0.get()
                state.global_t2p_rt_core_ts_scopeCompiler_76303____52087af8c7.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd(state, local_t2p_l625_0c37b66775_0, local_t2p_l626_61cc1c48af_1, local_t2p_l627_ec02110cf1_2, local_t2p_l628_7e537a3793_3, local_t2p_l629_84820646ce_4):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd"
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd = True
    with state._heap.frame(state, (local_t2p_l625_0c37b66775_0, local_t2p_l626_61cc1c48af_1, local_t2p_l627_ec02110cf1_2, local_t2p_l628_7e537a3793_3, local_t2p_l629_84820646ce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l625_0c37b66775_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l626_61cc1c48af_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l627_ec02110cf1_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l628_7e537a3793_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_82676____b49b4ca513(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = value_17.clone() if value_17 is not None else None
                        value_19 = _Cell(value_18)
                        return value_16(value_19)
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_82676____b49b4ca513, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_t2p_static_fn_82676____b49b4ca513), (state, capture0,))
                value_20 = _roots.keep(value_16(value_15))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_7, value_9, value_11, value_12, value_13, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l630_3cf3c6f06c_22 = value_22
                _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l630_3cf3c6f06c_22
                value_25 = value_24.tag
                value_26 = value_25 != 7
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_27)
                        state._heap.poll()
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
                value_28 = None
                try:
                    value_30 = local_t2p_l630_3cf3c6f06c_22
                    if value_30.tag != 7:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_29 = value_32
                except PortableFault as value_33:
                    value_28 = value_33
                    value_29 = None
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_34)
                _stmt_stack[-1].append(value_35)
                if value_28 is not None:
                    raise value_28
                value_29._cell(0).value = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l630_3cf3c6f06c_22
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("prototype")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l629_84820646ce_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(False)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_38, value_39, value_41, value_42, value_43, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l630_3cf3c6f06c_22
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("GeneratorFunction.instance")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l630_3cf3c6f06c_22
                _roots.operands[0].append(value_51)
                return value_51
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

_linked_fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d = False
def fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d(state, local_t2p_l676_0cbaeab165_0):
    "Generated function: fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d"
    global _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d = True
    with state._heap.frame(state, (local_t2p_l676_0cbaeab165_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l676_0cbaeab165_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4(capture0):
                    def invoke(argument1, argument2, argument3):
                        return unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_88139____0a96695429(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_5 = capture0.get()
                        value_6 = value_5.clone() if value_5 is not None else None
                        value_7 = _Cell(value_6)
                        return value_4(value_7)
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_88139____0a96695429, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_t2p_static_fn_88139____0a96695429), (state, capture0,))
                value_8 = _roots.keep(value_4(value_3))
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

_linked_fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5 = False
def fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5(state, local_t2p_l730_a369769739_0):
    "Generated function: fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5"
    global _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5 = True
    with state._heap.frame(state, (local_t2p_l730_a369769739_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l730_a369769739_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l730_a369769739_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l731_e461b371ea_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l731_e461b371ea_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l731_e461b371ea_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 10
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l731_e461b371ea_9
                                if value_15.tag != 10:
                                    raise PortableFault(1, None)
                                value_16 = value_15.cells[3].get()
                                value_17 = value_16 == ""
                                value_14 = value_17
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l730_a369769739_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18.tag != 7:
                                        raise PortableFault(1, None)
                                    value_19 = value_18._read(0)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_20, value_21)
                                    local_t2p_l732_e28acc78b3_22 = value_22
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_24 = local_t2p_l732_e28acc78b3_22
                                    value_25 = value_24 >= 0.0
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l732_e28acc78b3_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_27 = local_t2p_l730_a369769739_0.get()
                                                    if value_27.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_28 = value_27._read(0)
                                                    if value_28 is None:
                                                        raise PortableFault(1, None)
                                                    value_29 = value_28.get()
                                                    value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    value_32 = local_t2p_l732_e28acc78b3_22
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
                                                    local_t2p_l733_6213e045f8_35 = value_35
                                                    _roots.scopes[-1].append(local_t2p_l733_6213e045f8_35)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l733_6213e045f8_35
                                                    if value_37 is None:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                                    value_40 = not (value_39)
                                                    value_41 = value_40
                                                    if value_40:
                                                        value_42 = local_t2p_l733_6213e045f8_35
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                                                        value_45 = not (value_44)
                                                        value_41 = value_45
                                                    value_46 = value_41
                                                    if value_41:
                                                        value_47 = local_t2p_l733_6213e045f8_35
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = value_49.tag
                                                        value_51 = value_50 == 7
                                                        value_46 = value_51
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            value_52 = local_t2p_l733_6213e045f8_35
                                                            if value_52 is None:
                                                                raise PortableFault(1, None)
                                                            value_53 = value_52.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                                            _stmt_stack[-1].append(value_54)
                                                            _roots.operands[0].append(value_54)
                                                            return (value_54,)
                                                    else:
                                                        pass
                                        _forwarded = value_26()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                            else:
                                pass
                else:
                    pass
            try:
                value_55 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_56,))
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

_linked_fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd = False
def fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd(state, local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1):
    "Generated function: fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd"
    global _linked_fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd = True
    with state._heap.frame(state, (local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l801_04995216b3_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l801_04995216b3_3)
                    value_6 = value_5
                local_t2p_l802_ff0ab0d4d6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l802_ff0ab0d4d6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l800_01416cdfca_1.get()
                value_9 = value_8 >= 1.0
                value_10 = not (value_9)
                if value_10:
                    try:
                        value_11 = local_t2p_l802_ff0ab0d4d6_6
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
            try:
                value_12 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 - 1.0
                local_t2p_l803_d977491218_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l799_63244c57b8_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l803_d977491218_17
                                value_23 = value_22 >= 0.0
                                value_24 = value_23
                                if value_23:
                                    value_25 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l803_d977491218_17
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    _stmt_stack[-1].append(value_30)
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l799_63244c57b8_0.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_33, value_35)
                                    value_37 = not (value_36)
                                    value_24 = value_37
                                value_38 = value_24
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_38:
                                break
                            try:
                                try:
                                    value_39 = local_t2p_l803_d977491218_17
                                    value_40 = value_39 - 1.0
                                    local_t2p_l803_d977491218_17 = value_40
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
                        value_41 = local_t2p_l803_d977491218_17
                        value_42 = value_41 - 1.0
                        local_t2p_l803_d977491218_17 = value_42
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
                while True:
                    try:
                        value_43 = local_t2p_l803_d977491218_17
                        value_44 = value_43 >= 0.0
                        value_45 = value_44
                        if value_44:
                            value_46 = local_t2p_l802_ff0ab0d4d6_6
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_50 + 1.0
                            value_52 = local_t2p_l800_01416cdfca_1.get()
                            value_53 = value_51 <= value_52
                            value_45 = value_53
                        value_54 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_54:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_55 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                value_57 = local_t2p_l803_d977491218_17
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
                                local_t2p_l804_35ac0914a3_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l804_35ac0914a3_60)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l802_ff0ab0d4d6_6
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = local_t2p_l804_35ac0914a3_60
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                        value_67 = local_t2p_l804_35ac0914a3_60
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105083____3a423fe0d2(value_66, value_69)
                                        local_t2p_l805_7b21692dbc_70 = _roots.bind(_Cell(value_70))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_72 = _roots.keep(local_t2p_l805_7b21692dbc_70)
                                    value_73 = value_72
                                value_74 = value_63.capacity
                                try:
                                    value_63.cells.append(_Cell(value_73))
                                    value_75 = len(value_63.cells)
                                    value_63.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                    if value_63.capacity != value_74:
                                        value_63.owner = object()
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
                                value_76 = local_t2p_l803_d977491218_17
                                value_77 = value_76 - 1.0
                                local_t2p_l803_d977491218_17 = value_77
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
                value_78 = local_t2p_l802_ff0ab0d4d6_6
                _roots.operands[0].append(value_78)
                return value_78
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

_linked_fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126 = False
def fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, local_t2p_l865_9958778c42_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126"
    global _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126, unit_232313f05355, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126 = True
    with state._heap.frame(state, (local_t2p_l865_9958778c42_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l865_9958778c42_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_7)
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

def fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, local_t2p_l866_cb98f1d38d_0):
    "Generated function: fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d"
    with state._heap.frame(state, (local_t2p_l866_cb98f1d38d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l866_cb98f1d38d_0.get()
                raise PortableFault(1, value_2)
                return None
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, local_t2p_l1011_0b8148a55f_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b"
    with state._heap.frame(state, (local_t2p_l1011_0b8148a55f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1011_0b8148a55f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = local_t2p_l1011_0b8148a55f_0.get()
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
                value_8 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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

_linked_fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea = False
def fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea(state, local_t2p_l1132_4570ac54ee_0):
    "Generated function: fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea"
    global _linked_fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea = True
    with state._heap.frame(state, (local_t2p_l1132_4570ac54ee_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1132_4570ac54ee_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1133_0ef4a9882e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1133_0ef4a9882e_5)
                    value_8 = value_7
                local_t2p_l1134_0760a10d62_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1134_0760a10d62_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l1134_0760a10d62_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_19 = 0.0
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_21 = value_18.cells[value_20].get()
                    value_22 = value_21 == 45.0
                    value_16 = value_22
                local_t2p_l1135_2adecf0759_22 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1135_2adecf0759_22
                if value_24:
                    value_25 = 1.0
                else:
                    value_25 = 0.0
                local_t2p_l1136_47c7ec5d96_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l1137_12b0df9f81_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1137_12b0df9f81_27)
                    value_30 = value_29
                local_t2p_l1138_803c20f5a9_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l1136_47c7ec5d96_25
                local_t2p_l1139_adc0719576_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = local_t2p_l1134_0760a10d62_8
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = local_t2p_l1136_47c7ec5d96_25
                value_40 = value_38 - value_39
                if 4.0 == 0.0:
                    value_41 = float('nan')
                else:
                    try:
                        value_41 = math.fmod(value_40, 4.0)
                    except ValueError:
                        value_41 = float('nan')
                local_t2p_l1140_d1dba124eb_41 = value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1141_7fa8b14fcb_42 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_44 = local_t2p_l1140_d1dba124eb_41
                        value_45 = value_44 > 0.0
                        value_46 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_46:
                        break
                    try:
                        try:
                            value_47 = local_t2p_l1141_7fa8b14fcb_42
                            value_48 = value_47 * 10.0
                            value_49 = local_t2p_l1134_0760a10d62_8
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = local_t2p_l1139_adc0719576_32
                            value_52 = value_51
                            if math.isnan(value_52):
                                value_52 = 0
                            elif math.isinf(value_52):
                                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                            else:
                                value_52 = int(value_52)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            if value_53 < 0 or value_53 >= len(value_50.cells):
                                raise PortableFault(1, None)
                            value_54 = value_50.cells[value_53].get()
                            value_55 = value_48 + value_54
                            value_56 = value_55 - 48.0
                            local_t2p_l1141_7fa8b14fcb_42 = value_56
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_57 = local_t2p_l1139_adc0719576_32
                            value_58 = value_57 + 1.0
                            local_t2p_l1139_adc0719576_32 = value_58
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_59 = local_t2p_l1140_d1dba124eb_41
                            value_60 = value_59 - 1.0
                            local_t2p_l1140_d1dba124eb_41 = value_60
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
                value_61 = local_t2p_l1139_adc0719576_32
                value_62 = local_t2p_l1136_47c7ec5d96_25
                value_63 = value_61 > value_62
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l1138_803c20f5a9_30.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(1.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1141_7fa8b14fcb_42
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_65, value_66, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l1138_803c20f5a9_30.value = value_69
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                while True:
                    try:
                        value_70 = local_t2p_l1139_adc0719576_32
                        value_71 = local_t2p_l1134_0760a10d62_8
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        value_73 = len(value_72.cells)
                        value_74 = int(value_73) & ((1 << 64) - 1)
                        value_75 = float(value_74)
                        value_76 = value_70 < value_75
                        value_77 = value_76
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_77:
                        break
                    try:
                        try:
                            value_78 = local_t2p_l1134_0760a10d62_8
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_80 = local_t2p_l1139_adc0719576_32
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
                            value_84 = value_83 - 48.0
                            value_85 = value_84 * 1000.0
                            value_86 = local_t2p_l1134_0760a10d62_8
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_88 = local_t2p_l1139_adc0719576_32
                            value_89 = value_88 + 1.0
                            value_90 = value_89
                            if math.isnan(value_90):
                                value_90 = 0
                            elif math.isinf(value_90):
                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                            else:
                                value_90 = int(value_90)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            if value_91 < 0 or value_91 >= len(value_87.cells):
                                raise PortableFault(1, None)
                            value_92 = value_87.cells[value_91].get()
                            value_93 = value_92 - 48.0
                            value_94 = value_93 * 100.0
                            value_95 = value_85 + value_94
                            value_96 = local_t2p_l1134_0760a10d62_8
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = local_t2p_l1139_adc0719576_32
                            value_99 = value_98 + 2.0
                            value_100 = value_99
                            if math.isnan(value_100):
                                value_100 = 0
                            elif math.isinf(value_100):
                                value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                            else:
                                value_100 = int(value_100)
                            value_101 = int(value_100) & ((1 << 64) - 1)
                            if value_101 < 0 or value_101 >= len(value_97.cells):
                                raise PortableFault(1, None)
                            value_102 = value_97.cells[value_101].get()
                            value_103 = value_102 - 48.0
                            value_104 = value_103 * 10.0
                            value_105 = value_95 + value_104
                            value_106 = local_t2p_l1134_0760a10d62_8
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            value_108 = local_t2p_l1139_adc0719576_32
                            value_109 = value_108 + 3.0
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
                            value_113 = value_105 + value_112
                            value_114 = value_113 - 48.0
                            local_t2p_l1141_7fa8b14fcb_42 = value_114
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l1138_803c20f5a9_30.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(10000.0)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l1141_7fa8b14fcb_42
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_116, value_117, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l1138_803c20f5a9_30.value = value_120
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_121 = local_t2p_l1139_adc0719576_32
                            value_122 = value_121 + 4.0
                            local_t2p_l1139_adc0719576_32 = value_122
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
                        value_123 = local_t2p_l1135_2adecf0759_22
                        value_124 = local_t2p_l1138_803c20f5a9_30.get()
                        value_125 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_123, value_124)
                        local_t2p_l1142_1894439895_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l1142_1894439895_125)
                    value_128 = value_127
                _roots.operands[0].append(value_128)
                return value_128
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_bigintMake_149018____118274a36f = False
def fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1):
    "Generated function: fn_t2p_rt_core_ts_bigintMake_149018____118274a36f"
    global _linked_fn_t2p_rt_core_ts_bigintMake_149018____118274a36f, unit_524762336638, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_bigintMake_149018____118274a36f:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_bigintMake_149018____118274a36f = True
    with state._heap.frame(state, (local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1143_8eebfb4069_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1144_c87b11c899_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(10.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_bigintFromDigits_138657___57cb18fdfb(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2 = False
def fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2(state, local_t2p_l1166_b1b476dc6f_0, local_t2p_l1167_fd2efa5cf4_1):
    "Generated function: fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2"
    global _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2, unit_51fda80c043a, unit_524762336638, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2 = True
    with state._heap.frame(state, (local_t2p_l1166_b1b476dc6f_0, local_t2p_l1167_fd2efa5cf4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1167_fd2efa5cf4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6(state, value_4)
                local_t2p_l1168_3f78e27409_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1168_3f78e27409_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1166_b1b476dc6f_0.get()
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
                            value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf(state)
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
                value_16 = local_t2p_l1166_b1b476dc6f_0.get()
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
                        value_21 = local_t2p_l1166_b1b476dc6f_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1168_3f78e27409_5
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_20, value_28)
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
                value_30 = local_t2p_l1166_b1b476dc6f_0.get()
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
                        local_t2p_l1169_09211bbcc4_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l1169_09211bbcc4_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_33, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1168_3f78e27409_5
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_41, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l1170_35fe6f9258_44 = value_44
                _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_47 = local_t2p_l1170_35fe6f9258_44
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = _Cell(1.0)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l1171_ea6239606a_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1171_ea6239606a_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_48, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_46, value_56)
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

_linked_fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f = False
def fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1):
    "Generated function: fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f"
    global _linked_fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f = True
    with state._heap.frame(state, (local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1539_13f4ece946_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("normalize")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_4, value_5)
                local_t2p_l1541_ba1e5be0e1_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1540_6320537a83_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1542_f50184dca6_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1542_f50184dca6_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1542_f50184dca6_11
                value_14 = value_13.tag
                value_15 = value_14 == 0
                if value_15:
                    value_16 = "NFC"
                else:
                    value_17 = local_t2p_l1542_f50184dca6_11
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_18)
                    value_16 = value_19
                local_t2p_l1543_5841177602_19 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1543_5841177602_19
                value_22 = value_21 != "NFC"
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l1543_5841177602_19
                    value_25 = value_24 != "NFD"
                    value_23 = value_25
                value_26 = value_23
                if value_23:
                    value_27 = local_t2p_l1543_5841177602_19
                    value_28 = value_27 != "NFKC"
                    value_26 = value_28
                value_29 = value_26
                if value_26:
                    value_30 = local_t2p_l1543_5841177602_19
                    value_31 = value_30 != "NFKD"
                    value_29 = value_31
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("The normalization form should be one of NFC, NFD, NFKC, NFKD.")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_36)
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
                with _roots.heap.scope_context:
                    try:
                        value_38 = local_t2p_l1541_ba1e5be0e1_6
                        value_39 = value_38.encode('utf-16-le')
                        def value_40(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_41 = value_40(value_39)
                        local_t2p_l1544_fd520a9449_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l1544_fd520a9449_41)
                    value_44 = value_43
                local_t2p_l1545_5900c977cb_44 = value_44
                _roots.scopes[-1].append(local_t2p_l1545_5900c977cb_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1546_4e29da307b_45 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_47 = local_t2p_l1546_4e29da307b_45
                            value_48 = local_t2p_l1545_5900c977cb_44
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = len(value_49.cells)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            value_52 = float(value_51)
                            value_53 = value_47 < value_52
                            value_54 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l1545_5900c977cb_44
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l1546_4e29da307b_45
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
                                value_61 = value_60 >= 128.0
                                if value_61:
                                    with _roots.heap.statement_context:
                                        value_62 = _Cell("t2p: normalize of a string beyond ASCII is not translated yet")
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_62)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_64 = local_t2p_l1546_4e29da307b_45
                                value_65 = value_64 + 1.0
                                local_t2p_l1546_4e29da307b_45 = value_65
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
                value_66 = local_t2p_l1541_ba1e5be0e1_6
                value_67 = value_66
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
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

_linked_fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694 = False
def fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694(state, local_t2p_l1547_fc82b9e6d7_0, local_t2p_l1548_6a253081ef_1):
    "Generated function: fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694"
    global _linked_fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringIsWellFormed_181778_28effac694 = True
    with state._heap.frame(state, (local_t2p_l1547_fc82b9e6d7_0, local_t2p_l1548_6a253081ef_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1547_fc82b9e6d7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = False
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
                        _stmt_stack[-1].append(value_7)
                        state._heap.poll()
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
                value_8 = local_t2p_l1547_fc82b9e6d7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isWellFormed")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = True
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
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

_linked_fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef = False
def fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef(state, local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1):
    "Generated function: fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef"
    global _linked_fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef = True
    with state._heap.frame(state, (local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1678_c6eacc41ab_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1680_abe991f14e_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1679_46fe852cfd_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1681_d4ba3146b3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1681_d4ba3146b3_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1681_d4ba3146b3_10
                value_13 = value_12.tag
                value_14 = value_13 == 0
                if value_14:
                    value_15 = ","
                else:
                    value_16 = local_t2p_l1681_d4ba3146b3_10
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_17)
                    value_15 = value_18
                local_t2p_l1682_9317f877b3_18 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1678_c6eacc41ab_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = value_20.tag
                value_22 = value_21 != 7
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: missing array join receiver")
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        raise _Return(value_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    local_t2p_l1683_417405a233_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l1683_417405a233_24
                            value_27 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_34 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l1683_417405a233_24
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1678_c6eacc41ab_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40.tag != 7:
                                    raise PortableFault(1, None)
                                value_41 = value_40._read(0)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _reference_identity(value_39) == _reference_identity(value_41)
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_43 = ""
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                        _stmt_stack[-1].append(value_44)
                                        state._heap.poll()
                                        raise _Return(value_44)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_45 = local_t2p_l1683_417405a233_24
                                value_46 = value_45 + 1.0
                                local_t2p_l1683_417405a233_24 = value_46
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
                value_47 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1678_c6eacc41ab_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                _stmt_stack[-1].append(value_50)
                value_51 = value_48.capacity
                try:
                    value_48.cells.append(_Cell(value_50))
                    value_52 = len(value_48.cells)
                    value_48.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_48.capacity != value_51:
                        value_48.owner = object()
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
            with _roots.heap.statement_context:
                value_53 = None
                try:
                    try:
                        try:
                            local_t2p_l1684_164d789558_54 = ""
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l1685_791d5f4095_55 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_57 = local_t2p_l1685_791d5f4095_55
                                        value_58 = local_t2p_l1680_abe991f14e_5
                                        value_59 = value_57 < value_58
                                        value_60 = value_59
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_60:
                                        break
                                    try:
                                        def value_61():
                                            nonlocal local_t2p_l1680_abe991f14e_5, local_t2p_l1682_9317f877b3_18, local_t2p_l1684_164d789558_54, local_t2p_l1685_791d5f4095_55
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_62 = local_t2p_l1685_791d5f4095_55
                                                    value_63 = value_62 > 0.0
                                                    if value_63:
                                                        try:
                                                            value_64 = local_t2p_l1684_164d789558_54
                                                            value_65 = local_t2p_l1682_9317f877b3_18
                                                            value_66 = value_64 + value_65
                                                            local_t2p_l1684_164d789558_54 = value_66
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_67 = local_t2p_l1678_c6eacc41ab_0.get()
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = local_t2p_l1685_791d5f4095_55
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_68, value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    local_t2p_l1686_fc54688f4c_71 = value_71
                                                    _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_71)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_73 = local_t2p_l1686_fc54688f4c_71
                                                    value_74 = value_73.tag
                                                    value_75 = value_74 != 0
                                                    value_76 = value_75
                                                    if value_75:
                                                        value_77 = local_t2p_l1686_fc54688f4c_71
                                                        value_78 = value_77.tag
                                                        value_79 = value_78 != 1
                                                        value_76 = value_79
                                                    if value_76:
                                                        with _roots.heap.statement_context:
                                                            value_80 = local_t2p_l1684_164d789558_54
                                                            value_81 = local_t2p_l1686_fc54688f4c_71
                                                            value_82 = _Cell(value_81)
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_82)
                                                            value_84 = value_80 + value_83
                                                            local_t2p_l1684_164d789558_54 = value_84
                                                    else:
                                                        pass
                                        value_61()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_85():
                                            nonlocal local_t2p_l1680_abe991f14e_5, local_t2p_l1682_9317f877b3_18, local_t2p_l1684_164d789558_54, local_t2p_l1685_791d5f4095_55
                                            try:
                                                value_86 = local_t2p_l1685_791d5f4095_55
                                                value_87 = value_86 + 1.0
                                                local_t2p_l1685_791d5f4095_55 = value_87
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_85()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l1684_164d789558_54
                            value_89 = value_88
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                            _stmt_stack[-1].append(value_90)
                            state._heap.poll()
                            raise _Return(value_90)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_54:
                        raise
                except BaseException as value_54:
                    value_53 = value_54
                if not isinstance(value_53, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_53):
                            _stmt_stack.append([])
                            try:
                                value_91 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = len(value_92.cells)
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                value_95 = value_94 > 0
                                if value_95:
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = state.global_t2p_rt_core_ts_joiningArrays_196648____59c4f90bef.get()
                                        _stmt_stack[-1].append(value_97)
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = len(value_98.cells)
                                        value_100 = int(value_99) & ((1 << 64) - 1)
                                        value_101 = value_100 - 1
                                        value_102 = int(value_101) & ((1 << 64) - 1)
                                        if value_96 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_96.get()
                                        _stmt_stack[-1].append(value_103)
                                        if value_102 < 0 or value_102 > len(value_103.cells):
                                            raise PortableFault(1, None)
                                        for value_104 in value_103.cells[value_102:]:
                                            value_104.clear()
                                        del value_103.cells[value_102:]
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    except BaseException as value_54:
                        value_53 = value_54
                if value_53 is not None:
                    raise value_53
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

_linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d = False
def fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d(state, local_t2p_l1933_0e7d03d5a6_0, local_t2p_l1934_a5aa7af499_1, local_t2p_l1935_873eb7d470_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d"
    global _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21534_c624ab656d = True
    with state._heap.frame(state, (local_t2p_l1933_0e7d03d5a6_0, local_t2p_l1934_a5aa7af499_1, local_t2p_l1935_873eb7d470_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1933_0e7d03d5a6_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l1936_768769824c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1936_768769824c_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l1934_a5aa7af499_1.get()
                value_9 = value_8 + 1.0
                local_t2p_l1937_6f7a999de9_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1937_6f7a999de9_9
                value_12 = local_t2p_l1935_873eb7d470_2.get()
                value_13 = value_11 == value_12
                if value_13:
                    try:
                        return 1.0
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
                local_t2p_l1938_52ba017917_13 = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l1936_768769824c_6
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l1937_6f7a999de9_9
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
                local_t2p_l1939_9246affe1b_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1939_9246affe1b_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1933_0e7d03d5a6_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1939_9246affe1b_20
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1936_768769824c_6
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1937_6f7a999de9_9
                value_29 = value_28 - 1.0
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_32 = value_27.cells[value_31].get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_23, value_25, value_33)
                value_35 = value_34 < 0.0
                local_t2p_l1940_2435d75da1_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l1939_9246affe1b_20
                local_t2p_l1941_e81d1b1fb1_37 = _roots.bind(_Cell(value_37))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_39 = local_t2p_l1937_6f7a999de9_9
                    value_40 = value_39 + 1.0
                    local_t2p_l1942_30afcc0432_40 = value_40
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_42 = local_t2p_l1942_30afcc0432_40
                            value_43 = local_t2p_l1935_873eb7d470_2.get()
                            value_44 = value_42 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = local_t2p_l1936_768769824c_6
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = local_t2p_l1942_30afcc0432_40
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
                                    local_t2p_l1943_6e28042bce_51 = value_51
                                    _roots.scopes[-1].append(local_t2p_l1943_6e28042bce_51)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l1933_0e7d03d5a6_0.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l1943_6e28042bce_51
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l1941_e81d1b1fb1_37.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_54, value_56, value_58)
                                    local_t2p_l1944_e286f8afbd_59 = value_59
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_61 = local_t2p_l1940_2435d75da1_35
                                    if value_61:
                                        def value_62():
                                            nonlocal local_t2p_l1937_6f7a999de9_9, local_t2p_l1938_52ba017917_13, local_t2p_l1940_2435d75da1_35, local_t2p_l1942_30afcc0432_40, local_t2p_l1944_e286f8afbd_59
                                            with _roots.heap.statement_context:
                                                value_63 = local_t2p_l1944_e286f8afbd_59
                                                value_64 = value_63 >= 0.0
                                                if value_64:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_62()
                                    else:
                                        def value_65():
                                            nonlocal local_t2p_l1937_6f7a999de9_9, local_t2p_l1938_52ba017917_13, local_t2p_l1940_2435d75da1_35, local_t2p_l1942_30afcc0432_40, local_t2p_l1944_e286f8afbd_59
                                            with _roots.heap.statement_context:
                                                value_66 = local_t2p_l1944_e286f8afbd_59
                                                value_67 = value_66 < 0.0
                                                if value_67:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_65()
                                try:
                                    value_68 = local_t2p_l1943_6e28042bce_51
                                    local_t2p_l1941_e81d1b1fb1_37.value = value_68
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_69 = local_t2p_l1938_52ba017917_13
                                    value_70 = value_69 + 1.0
                                    local_t2p_l1938_52ba017917_13 = value_70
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
                                value_71 = local_t2p_l1942_30afcc0432_40
                                value_72 = value_71 + 1.0
                                local_t2p_l1942_30afcc0432_40 = value_72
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
                value_73 = local_t2p_l1940_2435d75da1_35
                if value_73:
                    try:
                        value_74 = local_t2p_l1934_a5aa7af499_1.get()
                        local_t2p_l1945_c177fcdab3_74 = value_74
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_76 = local_t2p_l1934_a5aa7af499_1.get()
                        value_77 = local_t2p_l1938_52ba017917_13
                        value_78 = value_76 + value_77
                        value_79 = value_78 - 1.0
                        local_t2p_l1946_3867da3718_79 = value_79
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_81 = local_t2p_l1945_c177fcdab3_74
                                value_82 = local_t2p_l1946_3867da3718_79
                                value_83 = value_81 < value_82
                                value_84 = value_83
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_84:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_85 = local_t2p_l1936_768769824c_6
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_87 = local_t2p_l1945_c177fcdab3_74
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
                                        local_t2p_l1947_7d23d56ec0_90 = value_90
                                        _roots.scopes[-1].append(local_t2p_l1947_7d23d56ec0_90)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_92 = None
                                        try:
                                            value_94 = local_t2p_l1936_768769824c_6
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_93 = value_95
                                        except PortableFault as value_96:
                                            value_92 = value_96
                                            value_93 = None
                                        value_97 = local_t2p_l1945_c177fcdab3_74
                                        value_98 = value_97
                                        if math.isnan(value_98):
                                            value_98 = 0
                                        elif math.isinf(value_98):
                                            value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                        else:
                                            value_98 = int(value_98)
                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                        value_100 = local_t2p_l1936_768769824c_6
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_101 = value_100.get()
                                        value_102 = local_t2p_l1946_3867da3718_79
                                        value_103 = value_102
                                        if math.isnan(value_103):
                                            value_103 = 0
                                        elif math.isinf(value_103):
                                            value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                        else:
                                            value_103 = int(value_103)
                                        value_104 = int(value_103) & ((1 << 64) - 1)
                                        if value_104 < 0 or value_104 >= len(value_101.cells):
                                            raise PortableFault(1, None)
                                        value_105 = value_101.cells[value_104].get()
                                        if value_92 is not None:
                                            raise value_92
                                        if value_99 < 0 or value_99 >= len(value_93.cells):
                                            raise PortableFault(1, None)
                                        value_93.cells[value_99].value = value_105
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_106 = None
                                        try:
                                            value_108 = local_t2p_l1936_768769824c_6
                                            if value_108 is None:
                                                raise PortableFault(1, None)
                                            value_109 = value_108.get()
                                            value_107 = value_109
                                        except PortableFault as value_110:
                                            value_106 = value_110
                                            value_107 = None
                                        value_111 = local_t2p_l1946_3867da3718_79
                                        value_112 = value_111
                                        if math.isnan(value_112):
                                            value_112 = 0
                                        elif math.isinf(value_112):
                                            value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                        else:
                                            value_112 = int(value_112)
                                        value_113 = int(value_112) & ((1 << 64) - 1)
                                        value_114 = local_t2p_l1947_7d23d56ec0_90
                                        if value_106 is not None:
                                            raise value_106
                                        if value_113 < 0 or value_113 >= len(value_107.cells):
                                            raise PortableFault(1, None)
                                        value_107.cells[value_113].value = value_114
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_115 = local_t2p_l1945_c177fcdab3_74
                                        value_116 = value_115 + 1.0
                                        local_t2p_l1945_c177fcdab3_74 = value_116
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_117 = local_t2p_l1946_3867da3718_79
                                        value_118 = value_117 - 1.0
                                        local_t2p_l1946_3867da3718_79 = value_118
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l1938_52ba017917_13
                return value_119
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

_linked_fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9 = False
def fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9(state, local_t2p_l2002_46b133a14b_0, local_t2p_l2003_7af383778a_1, local_t2p_l2004_c38ca3cb0f_2, local_t2p_l2005_5e6587bdf0_3, local_t2p_l2006_4eeafad773_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9"
    global _linked_fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9 = True
    with state._heap.frame(state, (local_t2p_l2002_46b133a14b_0, local_t2p_l2003_7af383778a_1, local_t2p_l2004_c38ca3cb0f_2, local_t2p_l2005_5e6587bdf0_3, local_t2p_l2006_4eeafad773_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l2002_46b133a14b_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l2007_8fcd3faea7_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l2004_c38ca3cb0f_2.get()
                local_t2p_l2008_5f870fe065_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2006_4eeafad773_4.get()
                local_t2p_l2009_f670b30780_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2007_8fcd3faea7_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2005_5e6587bdf0_3.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2009_f670b30780_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_sortSlice_216162____dd87319ed0(state, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2010_212b194a15_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2005_5e6587bdf0_3.get()
                value_23 = local_t2p_l2009_f670b30780_12
                value_24 = value_22 + value_23
                value_25 = value_24 - 1.0
                local_t2p_l2011_a12269e2a2_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = local_t2p_l2009_f670b30780_12
                value_28 = value_27 - 1.0
                local_t2p_l2012_bae27620fb_28 = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_30 = local_t2p_l2003_7af383778a_1.get()
                value_31 = local_t2p_l2008_5f870fe065_10
                value_32 = value_30 + value_31
                value_33 = value_32 - 1.0
                local_t2p_l2013_55024c2d40_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = None
                try:
                    value_37 = local_t2p_l2007_8fcd3faea7_8.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = local_t2p_l2011_a12269e2a2_25
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = local_t2p_l2007_8fcd3faea7_8.get()
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = local_t2p_l2013_55024c2d40_33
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
                if value_35 is not None:
                    raise value_35
                if value_42 < 0 or value_42 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_36.cells[value_42].value = value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = local_t2p_l2011_a12269e2a2_25
                value_50 = value_49 - 1.0
                local_t2p_l2011_a12269e2a2_25 = value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_51 = local_t2p_l2013_55024c2d40_33
                value_52 = value_51 - 1.0
                local_t2p_l2013_55024c2d40_33 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = local_t2p_l2008_5f870fe065_10
                value_54 = value_53 - 1.0
                local_t2p_l2008_5f870fe065_10 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2014_0259681da8_54 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l2008_5f870fe065_10
                value_57 = value_56 == 0.0
                if value_57:
                    try:
                        local_t2p_l2014_0259681da8_54 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l2009_f670b30780_12
                        value_59 = value_58 == 1.0
                        if value_59:
                            try:
                                local_t2p_l2014_0259681da8_54 = 2.0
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
                value_60 = local_t2p_l2002_46b133a14b_0.get()
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                value_62 = (value_61._fields[7].get() if value_61._addressed & (1 << 7) else value_61._fields[7])
                local_t2p_l2015_5f0ad967f0_62 = value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_64 = local_t2p_l2014_0259681da8_54
                        value_65 = value_64 == 0.0
                        value_66 = value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_66:
                        break
                    try:
                        try:
                            local_t2p_l2016_ca709060e8_66 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2017_f3861869a8_67 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_69 = local_t2p_l2014_0259681da8_54
                                    value_70 = value_69 == 0.0
                                    value_71 = value_70
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_71:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l2002_46b133a14b_0.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l2010_212b194a15_20.get()
                                        _stmt_stack[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l2012_bae27620fb_28
                                        value_77 = value_76
                                        if math.isnan(value_77):
                                            value_77 = 0
                                        elif math.isinf(value_77):
                                            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                        else:
                                            value_77 = int(value_77)
                                        value_78 = int(value_77) & ((1 << 64) - 1)
                                        if value_78 < 0 or value_78 >= len(value_75.cells):
                                            raise PortableFault(1, None)
                                        value_79 = value_75.cells[value_78].get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l2007_8fcd3faea7_8.get()
                                        _stmt_stack[-1].append(value_81)
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81.get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l2013_55024c2d40_33
                                        value_84 = value_83
                                        if math.isnan(value_84):
                                            value_84 = 0
                                        elif math.isinf(value_84):
                                            value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                        else:
                                            value_84 = int(value_84)
                                        value_85 = int(value_84) & ((1 << 64) - 1)
                                        if value_85 < 0 or value_85 >= len(value_82.cells):
                                            raise PortableFault(1, None)
                                        value_86 = value_82.cells[value_85].get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortCompare_213898____0c32be0910(state, value_73, value_80, value_87)
                                        value_89 = value_88 < 0.0
                                        if value_89:
                                            def value_90():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67
                                                try:
                                                    value_91 = None
                                                    try:
                                                        value_93 = local_t2p_l2007_8fcd3faea7_8.get()
                                                        if value_93 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93.get()
                                                        value_92 = value_94
                                                    except PortableFault as value_95:
                                                        value_91 = value_95
                                                        value_92 = None
                                                    value_96 = local_t2p_l2011_a12269e2a2_25
                                                    value_97 = value_96
                                                    if math.isnan(value_97):
                                                        value_97 = 0
                                                    elif math.isinf(value_97):
                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                    else:
                                                        value_97 = int(value_97)
                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                    value_99 = local_t2p_l2007_8fcd3faea7_8.get()
                                                    if value_99 is None:
                                                        raise PortableFault(1, None)
                                                    value_100 = value_99.get()
                                                    value_101 = local_t2p_l2013_55024c2d40_33
                                                    value_102 = value_101
                                                    if math.isnan(value_102):
                                                        value_102 = 0
                                                    elif math.isinf(value_102):
                                                        value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                                    else:
                                                        value_102 = int(value_102)
                                                    value_103 = int(value_102) & ((1 << 64) - 1)
                                                    if value_103 < 0 or value_103 >= len(value_100.cells):
                                                        raise PortableFault(1, None)
                                                    value_104 = value_100.cells[value_103].get()
                                                    if value_91 is not None:
                                                        raise value_91
                                                    if value_98 < 0 or value_98 >= len(value_92.cells):
                                                        raise PortableFault(1, None)
                                                    value_92.cells[value_98].value = value_104
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_105 = local_t2p_l2011_a12269e2a2_25
                                                    value_106 = value_105 - 1.0
                                                    local_t2p_l2011_a12269e2a2_25 = value_106
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_107 = local_t2p_l2013_55024c2d40_33
                                                    value_108 = value_107 - 1.0
                                                    local_t2p_l2013_55024c2d40_33 = value_108
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_109 = local_t2p_l2016_ca709060e8_66
                                                    value_110 = value_109 + 1.0
                                                    local_t2p_l2016_ca709060e8_66 = value_110
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_111 = local_t2p_l2008_5f870fe065_10
                                                    value_112 = value_111 - 1.0
                                                    local_t2p_l2008_5f870fe065_10 = value_112
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2017_f3861869a8_67 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_113 = local_t2p_l2008_5f870fe065_10
                                                    value_114 = value_113 == 0.0
                                                    if value_114:
                                                        try:
                                                            local_t2p_l2014_0259681da8_54 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l2016_ca709060e8_66
                                                            value_116 = local_t2p_l2015_5f0ad967f0_62
                                                            value_117 = value_115 >= value_116
                                                            if value_117:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_90()
                                        else:
                                            def value_118():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67
                                                try:
                                                    value_119 = None
                                                    try:
                                                        value_121 = local_t2p_l2007_8fcd3faea7_8.get()
                                                        if value_121 is None:
                                                            raise PortableFault(1, None)
                                                        value_122 = value_121.get()
                                                        value_120 = value_122
                                                    except PortableFault as value_123:
                                                        value_119 = value_123
                                                        value_120 = None
                                                    value_124 = local_t2p_l2011_a12269e2a2_25
                                                    value_125 = value_124
                                                    if math.isnan(value_125):
                                                        value_125 = 0
                                                    elif math.isinf(value_125):
                                                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                                    else:
                                                        value_125 = int(value_125)
                                                    value_126 = int(value_125) & ((1 << 64) - 1)
                                                    value_127 = local_t2p_l2010_212b194a15_20.get()
                                                    if value_127 is None:
                                                        raise PortableFault(1, None)
                                                    value_128 = value_127.get()
                                                    value_129 = local_t2p_l2012_bae27620fb_28
                                                    value_130 = value_129
                                                    if math.isnan(value_130):
                                                        value_130 = 0
                                                    elif math.isinf(value_130):
                                                        value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                                    else:
                                                        value_130 = int(value_130)
                                                    value_131 = int(value_130) & ((1 << 64) - 1)
                                                    if value_131 < 0 or value_131 >= len(value_128.cells):
                                                        raise PortableFault(1, None)
                                                    value_132 = value_128.cells[value_131].get()
                                                    if value_119 is not None:
                                                        raise value_119
                                                    if value_126 < 0 or value_126 >= len(value_120.cells):
                                                        raise PortableFault(1, None)
                                                    value_120.cells[value_126].value = value_132
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_133 = local_t2p_l2011_a12269e2a2_25
                                                    value_134 = value_133 - 1.0
                                                    local_t2p_l2011_a12269e2a2_25 = value_134
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_135 = local_t2p_l2012_bae27620fb_28
                                                    value_136 = value_135 - 1.0
                                                    local_t2p_l2012_bae27620fb_28 = value_136
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_137 = local_t2p_l2017_f3861869a8_67
                                                    value_138 = value_137 + 1.0
                                                    local_t2p_l2017_f3861869a8_67 = value_138
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_139 = local_t2p_l2009_f670b30780_12
                                                    value_140 = value_139 - 1.0
                                                    local_t2p_l2009_f670b30780_12 = value_140
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2016_ca709060e8_66 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l2009_f670b30780_12
                                                    value_142 = value_141 == 1.0
                                                    if value_142:
                                                        try:
                                                            local_t2p_l2014_0259681da8_54 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_143 = local_t2p_l2017_f3861869a8_67
                                                            value_144 = local_t2p_l2015_5f0ad967f0_62
                                                            value_145 = value_143 >= value_144
                                                            if value_145:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_118()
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
                            value_146 = local_t2p_l2014_0259681da8_54
                            value_147 = value_146 != 0.0
                            if value_147:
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
                            value_148 = local_t2p_l2015_5f0ad967f0_62
                            value_149 = value_148 + 1.0
                            local_t2p_l2015_5f0ad967f0_62 = value_149
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2018_b7ee36701f_149 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_151 = local_t2p_l2014_0259681da8_54
                                    value_152 = value_151 == 0.0
                                    value_153 = value_152
                                    if value_152:
                                        value_154 = local_t2p_l2018_b7ee36701f_149
                                        value_155 = value_154
                                        if not value_154:
                                            value_156 = local_t2p_l2016_ca709060e8_66
                                            value_157 = state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.get()
                                            value_158 = value_156 >= value_157
                                            value_155 = value_158
                                        value_159 = value_155
                                        if not value_155:
                                            value_160 = local_t2p_l2017_f3861869a8_67
                                            value_161 = state.global_t2p_rt_core_ts_sortMinGallop_213870____632ec844d6.get()
                                            value_162 = value_160 >= value_161
                                            value_159 = value_162
                                        value_153 = value_159
                                    value_163 = value_153
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_163:
                                    break
                                try:
                                    try:
                                        local_t2p_l2018_b7ee36701f_149 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_164 = local_t2p_l2015_5f0ad967f0_62
                                        value_165 = value_164 - 1.0
                                        local_t2p_l2015_5f0ad967f0_62 = value_165
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_166 = local_t2p_l2015_5f0ad967f0_62
                                        value_167 = value_166 < 1.0
                                        if value_167:
                                            def value_168():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67, local_t2p_l2018_b7ee36701f_149
                                                try:
                                                    local_t2p_l2015_5f0ad967f0_62 = 1.0
                                                finally:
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
                                    try:
                                        value_169 = None
                                        try:
                                            value_171 = local_t2p_l2002_46b133a14b_0.get()
                                            if value_171 is None:
                                                raise PortableFault(1, None)
                                            value_172 = value_171.get()
                                            value_170 = value_172
                                        except PortableFault as value_173:
                                            value_169 = value_173
                                            value_170 = None
                                        value_174 = local_t2p_l2015_5f0ad967f0_62
                                        if value_169 is not None:
                                            raise value_169
                                        value_170._cell(7).value = value_174
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_175 = local_t2p_l2008_5f870fe065_10
                                        value_176 = local_t2p_l2002_46b133a14b_0.get()
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = local_t2p_l2007_8fcd3faea7_8.get()
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = _Cell(value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = local_t2p_l2010_212b194a15_20.get()
                                        _stmt_stack[-1].append(value_180)
                                        if value_180 is None:
                                            raise PortableFault(1, None)
                                        value_181 = value_180.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = local_t2p_l2012_bae27620fb_28
                                        value_183 = value_182
                                        if math.isnan(value_183):
                                            value_183 = 0
                                        elif math.isinf(value_183):
                                            value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                        else:
                                            value_183 = int(value_183)
                                        value_184 = int(value_183) & ((1 << 64) - 1)
                                        if value_184 < 0 or value_184 >= len(value_181.cells):
                                            raise PortableFault(1, None)
                                        value_185 = value_181.cells[value_184].get()
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = local_t2p_l2003_7af383778a_1.get()
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = local_t2p_l2008_5f870fe065_10
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = local_t2p_l2008_5f870fe065_10
                                        value_192 = value_191 - 1.0
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortGallopRight_217896____7dbbdc9cec(state, value_177, value_179, value_186, value_188, value_190, value_193)
                                        value_195 = value_175 - value_194
                                        local_t2p_l2016_ca709060e8_66 = value_195
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_196 = local_t2p_l2016_ca709060e8_66
                                        value_197 = value_196 > 0.0
                                        if value_197:
                                            def value_198():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67, local_t2p_l2018_b7ee36701f_149
                                                try:
                                                    value_199 = local_t2p_l2011_a12269e2a2_25
                                                    value_200 = local_t2p_l2016_ca709060e8_66
                                                    value_201 = value_199 - value_200
                                                    local_t2p_l2011_a12269e2a2_25 = value_201
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_202 = local_t2p_l2013_55024c2d40_33
                                                    value_203 = local_t2p_l2016_ca709060e8_66
                                                    value_204 = value_202 - value_203
                                                    local_t2p_l2013_55024c2d40_33 = value_204
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_205 = local_t2p_l2007_8fcd3faea7_8.get()
                                                    _stmt_stack[-1].append(value_205)
                                                    value_206 = _Cell(value_205)
                                                    _stmt_stack[-1].append(value_206)
                                                    value_207 = local_t2p_l2013_55024c2d40_33
                                                    value_208 = value_207 + 1.0
                                                    value_209 = _Cell(value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = local_t2p_l2007_8fcd3faea7_8.get()
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = _Cell(value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = local_t2p_l2011_a12269e2a2_25
                                                    value_213 = value_212 + 1.0
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = local_t2p_l2016_ca709060e8_66
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_206, value_209, value_211, value_214, value_216)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_218 = local_t2p_l2008_5f870fe065_10
                                                    value_219 = local_t2p_l2016_ca709060e8_66
                                                    value_220 = value_218 - value_219
                                                    local_t2p_l2008_5f870fe065_10 = value_220
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_221 = local_t2p_l2008_5f870fe065_10
                                                    value_222 = value_221 == 0.0
                                                    if value_222:
                                                        try:
                                                            local_t2p_l2014_0259681da8_54 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_198()
                                        else:
                                            pass
                                    try:
                                        value_223 = None
                                        try:
                                            value_225 = local_t2p_l2007_8fcd3faea7_8.get()
                                            if value_225 is None:
                                                raise PortableFault(1, None)
                                            value_226 = value_225.get()
                                            value_224 = value_226
                                        except PortableFault as value_227:
                                            value_223 = value_227
                                            value_224 = None
                                        value_228 = local_t2p_l2011_a12269e2a2_25
                                        value_229 = value_228
                                        if math.isnan(value_229):
                                            value_229 = 0
                                        elif math.isinf(value_229):
                                            value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                        else:
                                            value_229 = int(value_229)
                                        value_230 = int(value_229) & ((1 << 64) - 1)
                                        value_231 = local_t2p_l2010_212b194a15_20.get()
                                        if value_231 is None:
                                            raise PortableFault(1, None)
                                        value_232 = value_231.get()
                                        value_233 = local_t2p_l2012_bae27620fb_28
                                        value_234 = value_233
                                        if math.isnan(value_234):
                                            value_234 = 0
                                        elif math.isinf(value_234):
                                            value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
                                        else:
                                            value_234 = int(value_234)
                                        value_235 = int(value_234) & ((1 << 64) - 1)
                                        if value_235 < 0 or value_235 >= len(value_232.cells):
                                            raise PortableFault(1, None)
                                        value_236 = value_232.cells[value_235].get()
                                        if value_223 is not None:
                                            raise value_223
                                        if value_230 < 0 or value_230 >= len(value_224.cells):
                                            raise PortableFault(1, None)
                                        value_224.cells[value_230].value = value_236
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_237 = local_t2p_l2011_a12269e2a2_25
                                        value_238 = value_237 - 1.0
                                        local_t2p_l2011_a12269e2a2_25 = value_238
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_239 = local_t2p_l2012_bae27620fb_28
                                        value_240 = value_239 - 1.0
                                        local_t2p_l2012_bae27620fb_28 = value_240
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_241 = local_t2p_l2009_f670b30780_12
                                        value_242 = value_241 - 1.0
                                        local_t2p_l2009_f670b30780_12 = value_242
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_243 = local_t2p_l2009_f670b30780_12
                                        value_244 = value_243 == 1.0
                                        if value_244:
                                            def value_245():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67, local_t2p_l2018_b7ee36701f_149
                                                try:
                                                    local_t2p_l2014_0259681da8_54 = 2.0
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
                                            value_245()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_246 = local_t2p_l2009_f670b30780_12
                                        value_247 = local_t2p_l2002_46b133a14b_0.get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = local_t2p_l2010_212b194a15_20.get()
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = local_t2p_l2007_8fcd3faea7_8.get()
                                        _stmt_stack[-1].append(value_251)
                                        if value_251 is None:
                                            raise PortableFault(1, None)
                                        value_252 = value_251.get()
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l2013_55024c2d40_33
                                        value_254 = value_253
                                        if math.isnan(value_254):
                                            value_254 = 0
                                        elif math.isinf(value_254):
                                            value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                        else:
                                            value_254 = int(value_254)
                                        value_255 = int(value_254) & ((1 << 64) - 1)
                                        if value_255 < 0 or value_255 >= len(value_252.cells):
                                            raise PortableFault(1, None)
                                        value_256 = value_252.cells[value_255].get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = local_t2p_l2009_f670b30780_12
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = local_t2p_l2009_f670b30780_12
                                        value_262 = value_261 - 1.0
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = unit_73e301235121.fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468(state, value_248, value_250, value_257, value_258, value_260, value_263)
                                        value_265 = value_246 - value_264
                                        local_t2p_l2017_f3861869a8_67 = value_265
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_266 = local_t2p_l2017_f3861869a8_67
                                        value_267 = value_266 > 0.0
                                        if value_267:
                                            def value_268():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67, local_t2p_l2018_b7ee36701f_149
                                                try:
                                                    value_269 = local_t2p_l2011_a12269e2a2_25
                                                    value_270 = local_t2p_l2017_f3861869a8_67
                                                    value_271 = value_269 - value_270
                                                    local_t2p_l2011_a12269e2a2_25 = value_271
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_272 = local_t2p_l2012_bae27620fb_28
                                                    value_273 = local_t2p_l2017_f3861869a8_67
                                                    value_274 = value_272 - value_273
                                                    local_t2p_l2012_bae27620fb_28 = value_274
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_275 = local_t2p_l2010_212b194a15_20.get()
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = _Cell(value_275)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = local_t2p_l2012_bae27620fb_28
                                                    value_278 = value_277 + 1.0
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = local_t2p_l2007_8fcd3faea7_8.get()
                                                    _stmt_stack[-1].append(value_280)
                                                    value_281 = _Cell(value_280)
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = local_t2p_l2011_a12269e2a2_25
                                                    value_283 = value_282 + 1.0
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = local_t2p_l2017_f3861869a8_67
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_276, value_279, value_281, value_284, value_286)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_288 = local_t2p_l2009_f670b30780_12
                                                    value_289 = local_t2p_l2017_f3861869a8_67
                                                    value_290 = value_288 - value_289
                                                    local_t2p_l2009_f670b30780_12 = value_290
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_291 = local_t2p_l2009_f670b30780_12
                                                    value_292 = value_291 == 1.0
                                                    if value_292:
                                                        try:
                                                            local_t2p_l2014_0259681da8_54 = 2.0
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
                                                    value_293 = local_t2p_l2009_f670b30780_12
                                                    value_294 = value_293 == 0.0
                                                    if value_294:
                                                        try:
                                                            local_t2p_l2014_0259681da8_54 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_268()
                                        else:
                                            pass
                                    try:
                                        value_295 = None
                                        try:
                                            value_297 = local_t2p_l2007_8fcd3faea7_8.get()
                                            if value_297 is None:
                                                raise PortableFault(1, None)
                                            value_298 = value_297.get()
                                            value_296 = value_298
                                        except PortableFault as value_299:
                                            value_295 = value_299
                                            value_296 = None
                                        value_300 = local_t2p_l2011_a12269e2a2_25
                                        value_301 = value_300
                                        if math.isnan(value_301):
                                            value_301 = 0
                                        elif math.isinf(value_301):
                                            value_301 = ((1 << 64) - 1) if value_301 > 0 else 0
                                        else:
                                            value_301 = int(value_301)
                                        value_302 = int(value_301) & ((1 << 64) - 1)
                                        value_303 = local_t2p_l2007_8fcd3faea7_8.get()
                                        if value_303 is None:
                                            raise PortableFault(1, None)
                                        value_304 = value_303.get()
                                        value_305 = local_t2p_l2013_55024c2d40_33
                                        value_306 = value_305
                                        if math.isnan(value_306):
                                            value_306 = 0
                                        elif math.isinf(value_306):
                                            value_306 = ((1 << 64) - 1) if value_306 > 0 else 0
                                        else:
                                            value_306 = int(value_306)
                                        value_307 = int(value_306) & ((1 << 64) - 1)
                                        if value_307 < 0 or value_307 >= len(value_304.cells):
                                            raise PortableFault(1, None)
                                        value_308 = value_304.cells[value_307].get()
                                        if value_295 is not None:
                                            raise value_295
                                        if value_302 < 0 or value_302 >= len(value_296.cells):
                                            raise PortableFault(1, None)
                                        value_296.cells[value_302].value = value_308
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_309 = local_t2p_l2011_a12269e2a2_25
                                        value_310 = value_309 - 1.0
                                        local_t2p_l2011_a12269e2a2_25 = value_310
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_311 = local_t2p_l2013_55024c2d40_33
                                        value_312 = value_311 - 1.0
                                        local_t2p_l2013_55024c2d40_33 = value_312
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_313 = local_t2p_l2008_5f870fe065_10
                                        value_314 = value_313 - 1.0
                                        local_t2p_l2008_5f870fe065_10 = value_314
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_315 = local_t2p_l2008_5f870fe065_10
                                        value_316 = value_315 == 0.0
                                        if value_316:
                                            def value_317():
                                                nonlocal local_t2p_l2008_5f870fe065_10, local_t2p_l2009_f670b30780_12, local_t2p_l2011_a12269e2a2_25, local_t2p_l2012_bae27620fb_28, local_t2p_l2013_55024c2d40_33, local_t2p_l2014_0259681da8_54, local_t2p_l2015_5f0ad967f0_62, local_t2p_l2016_ca709060e8_66, local_t2p_l2017_f3861869a8_67, local_t2p_l2018_b7ee36701f_149
                                                try:
                                                    local_t2p_l2014_0259681da8_54 = 1.0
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
                                            value_317()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_318 = local_t2p_l2014_0259681da8_54
                            value_319 = value_318 != 0.0
                            if value_319:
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
                            value_320 = local_t2p_l2015_5f0ad967f0_62
                            value_321 = value_320 + 1.0
                            local_t2p_l2015_5f0ad967f0_62 = value_321
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_322 = None
                            try:
                                value_324 = local_t2p_l2002_46b133a14b_0.get()
                                if value_324 is None:
                                    raise PortableFault(1, None)
                                value_325 = value_324.get()
                                value_323 = value_325
                            except PortableFault as value_326:
                                value_322 = value_326
                                value_323 = None
                            value_327 = local_t2p_l2015_5f0ad967f0_62
                            if value_322 is not None:
                                raise value_322
                            value_323._cell(7).value = value_327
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
                value_328 = local_t2p_l2014_0259681da8_54
                value_329 = value_328 == 1.0
                if value_329:
                    _stmt_stack.append([])
                    try:
                        value_330 = local_t2p_l2009_f670b30780_12
                        value_331 = value_330 > 0.0
                        if value_331:
                            _stmt_stack.append([])
                            try:
                                value_332 = local_t2p_l2010_212b194a15_20.get()
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = _Cell(0.0)
                                _stmt_stack[-1].append(value_334)
                                value_335 = local_t2p_l2007_8fcd3faea7_8.get()
                                _stmt_stack[-1].append(value_335)
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = local_t2p_l2011_a12269e2a2_25
                                value_338 = local_t2p_l2009_f670b30780_12
                                value_339 = value_338 - 1.0
                                value_340 = value_337 - value_339
                                value_341 = _Cell(value_340)
                                _stmt_stack[-1].append(value_341)
                                value_342 = local_t2p_l2009_f670b30780_12
                                value_343 = _Cell(value_342)
                                _stmt_stack[-1].append(value_343)
                                value_344 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_333, value_334, value_336, value_341, value_343)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    try:
                        value_345 = local_t2p_l2011_a12269e2a2_25
                        value_346 = local_t2p_l2008_5f870fe065_10
                        value_347 = value_345 - value_346
                        local_t2p_l2011_a12269e2a2_25 = value_347
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_348 = local_t2p_l2013_55024c2d40_33
                        value_349 = local_t2p_l2008_5f870fe065_10
                        value_350 = value_348 - value_349
                        local_t2p_l2013_55024c2d40_33 = value_350
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l2007_8fcd3faea7_8.get()
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = local_t2p_l2013_55024c2d40_33
                        value_354 = value_353 + 1.0
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = local_t2p_l2007_8fcd3faea7_8.get()
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = local_t2p_l2011_a12269e2a2_25
                        value_359 = value_358 + 1.0
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = local_t2p_l2008_5f870fe065_10
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = unit_232313f05355.fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, value_352, value_355, value_357, value_360, value_362)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_364 = None
                        try:
                            value_366 = local_t2p_l2007_8fcd3faea7_8.get()
                            if value_366 is None:
                                raise PortableFault(1, None)
                            value_367 = value_366.get()
                            value_365 = value_367
                        except PortableFault as value_368:
                            value_364 = value_368
                            value_365 = None
                        value_369 = local_t2p_l2011_a12269e2a2_25
                        value_370 = value_369
                        if math.isnan(value_370):
                            value_370 = 0
                        elif math.isinf(value_370):
                            value_370 = ((1 << 64) - 1) if value_370 > 0 else 0
                        else:
                            value_370 = int(value_370)
                        value_371 = int(value_370) & ((1 << 64) - 1)
                        value_372 = local_t2p_l2010_212b194a15_20.get()
                        if value_372 is None:
                            raise PortableFault(1, None)
                        value_373 = value_372.get()
                        value_374 = local_t2p_l2012_bae27620fb_28
                        value_375 = value_374
                        if math.isnan(value_375):
                            value_375 = 0
                        elif math.isinf(value_375):
                            value_375 = ((1 << 64) - 1) if value_375 > 0 else 0
                        else:
                            value_375 = int(value_375)
                        value_376 = int(value_375) & ((1 << 64) - 1)
                        if value_376 < 0 or value_376 >= len(value_373.cells):
                            raise PortableFault(1, None)
                        value_377 = value_373.cells[value_376].get()
                        if value_364 is not None:
                            raise value_364
                        if value_371 < 0 or value_371 >= len(value_365.cells):
                            raise PortableFault(1, None)
                        value_365.cells[value_371].value = value_377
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

_linked_fn_t2p_rt_core_ts_arraySort_228116____8e1e257432 = False
def fn_t2p_rt_core_ts_arraySort_228116____8e1e257432(state, local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1):
    "Generated function: fn_t2p_rt_core_ts_arraySort_228116____8e1e257432"
    global _linked_fn_t2p_rt_core_ts_arraySort_228116____8e1e257432, unit_232313f05355, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySort_228116____8e1e257432:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySort_228116____8e1e257432 = True
    with state._heap.frame(state, (local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2059_8a28fed5bd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2060_27627d0809_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2060_27627d0809_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2060_27627d0809_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2058_19d22b17ee_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_16], 1))
                        local_t2p_l2061_8bd6a5e5f5_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l2061_8bd6a5e5f5_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_12, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2062_97c7cb64ef_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2062_97c7cb64ef_22.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87(state, value_25)
                local_t2p_l2063_eb7db15486_26 = value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2063_eb7db15486_26
                value_29 = value_28 < 2.0
                if value_29:
                    try:
                        value_30 = local_t2p_l2062_97c7cb64ef_22.get()
                        _roots.operands[0].append(value_30)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_31 = _Vector([], 0)
                        local_t2p_l2064_4787004fb5_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l2064_4787004fb5_31)
                    value_34 = value_33
                local_t2p_l2065_f818bd569b_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2066_d5a66c5a64_35 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2067_d8eca857ac_36 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_38 = local_t2p_l2067_d8eca857ac_36
                            value_39 = local_t2p_l2063_eb7db15486_26
                            value_40 = value_38 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_42 = local_t2p_l2067_d8eca857ac_36
                                            local_t2p_l2068_5377bab668_42 = value_42
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_44 = local_t2p_l2068_5377bab668_42
                                        value_45 = value_44 == 0.0
                                        if value_45:
                                            value_46 = "0"
                                        else:
                                            value_47 = local_t2p_l2068_5377bab668_42
                                            value_48 = _roots.keep(_t2p_float_text(value_47, 64, "Decimal"))
                                            value_46 = value_48
                                        value_49 = _roots.keep(value_46)
                                    value_50 = "" + value_49
                                    value_51 = value_50
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    state._heap.poll()
                                    local_t2p_l2069_8a3b829e20_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l2062_97c7cb64ef_22.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l2069_8a3b829e20_52.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_55, value_57)
                                    if value_58:
                                        def value_59():
                                            nonlocal local_t2p_l2063_eb7db15486_26, local_t2p_l2066_d5a66c5a64_35, local_t2p_l2067_d8eca857ac_36
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = local_t2p_l2062_97c7cb64ef_22.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = local_t2p_l2069_8a3b829e20_52.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    local_t2p_l2070_dfad6d69bb_64 = value_64
                                                    _roots.scopes[-1].append(local_t2p_l2070_dfad6d69bb_64)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_66 = local_t2p_l2070_dfad6d69bb_64
                                                    value_67 = value_66.tag
                                                    value_68 = value_67 == 0
                                                    if value_68:
                                                        try:
                                                            value_69 = local_t2p_l2066_d5a66c5a64_35
                                                            value_70 = value_69 + 1.0
                                                            local_t2p_l2066_d5a66c5a64_35 = value_70
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l2065_f818bd569b_34.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            if value_71 is None:
                                                                raise PortableFault(1, None)
                                                            value_72 = value_71.get()
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = local_t2p_l2070_dfad6d69bb_64
                                                            value_74 = value_72.capacity
                                                            try:
                                                                value_72.cells.append(_Cell(value_73))
                                                                value_75 = len(value_72.cells)
                                                                value_72.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                                                if value_72.capacity != value_74:
                                                                    value_72.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                        value_59()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_76 = local_t2p_l2067_d8eca857ac_36
                                value_77 = value_76 + 1.0
                                local_t2p_l2067_d8eca857ac_36 = value_77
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
                value_78 = local_t2p_l2065_f818bd569b_34.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l2060_27627d0809_6
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_sortWork_226462____064b98bed3(state, value_79, value_81)
            except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l2065_f818bd569b_34.get()
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                local_t2p_l2071_b6da5a1728_87 = value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2072_1a51a01082_88 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_90 = local_t2p_l2072_1a51a01082_88
                            value_91 = local_t2p_l2071_b6da5a1728_87
                            value_92 = value_90 < value_91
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
                                value_94 = local_t2p_l2062_97c7cb64ef_22.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                with _roots.heap.scope_context:
                                    try:
                                        value_96 = local_t2p_l2072_1a51a01082_88
                                        local_t2p_l2073_d9ae32f1cd_96 = value_96
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_98 = local_t2p_l2073_d9ae32f1cd_96
                                    value_99 = value_98 == 0.0
                                    if value_99:
                                        value_100 = "0"
                                    else:
                                        value_101 = local_t2p_l2073_d9ae32f1cd_96
                                        value_102 = _roots.keep(_t2p_float_text(value_101, 64, "Decimal"))
                                        value_100 = value_102
                                    value_103 = _roots.keep(value_100)
                                value_104 = "" + value_103
                                value_105 = value_104
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                _stmt_stack[-1].append(value_106)
                                state._heap.poll()
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l2065_f818bd569b_34.get()
                                _stmt_stack[-1].append(value_108)
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l2072_1a51a01082_88
                                value_111 = value_110
                                if math.isnan(value_111):
                                    value_111 = 0
                                elif math.isinf(value_111):
                                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                else:
                                    value_111 = int(value_111)
                                value_112 = int(value_111) & ((1 << 64) - 1)
                                if value_112 < 0 or value_112 >= len(value_109.cells):
                                    raise PortableFault(1, None)
                                value_113 = value_109.cells[value_112].get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(True)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_95, value_107, value_114, value_115)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_117 = local_t2p_l2072_1a51a01082_88
                                value_118 = value_117 + 1.0
                                local_t2p_l2072_1a51a01082_88 = value_118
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
                try:
                    value_119 = local_t2p_l2071_b6da5a1728_87
                    local_t2p_l2074_aa09c032c7_119 = value_119
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_121 = local_t2p_l2074_aa09c032c7_119
                            value_122 = local_t2p_l2071_b6da5a1728_87
                            value_123 = local_t2p_l2066_d5a66c5a64_35
                            value_124 = value_122 + value_123
                            value_125 = value_121 < value_124
                            value_126 = value_125
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_126:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l2062_97c7cb64ef_22.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                with _roots.heap.scope_context:
                                    try:
                                        value_129 = local_t2p_l2074_aa09c032c7_119
                                        local_t2p_l2075_a1551d4a7a_129 = value_129
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_131 = local_t2p_l2075_a1551d4a7a_129
                                    value_132 = value_131 == 0.0
                                    if value_132:
                                        value_133 = "0"
                                    else:
                                        value_134 = local_t2p_l2075_a1551d4a7a_129
                                        value_135 = _roots.keep(_t2p_float_text(value_134, 64, "Decimal"))
                                        value_133 = value_135
                                    value_136 = _roots.keep(value_133)
                                value_137 = "" + value_136
                                value_138 = value_137
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                _stmt_stack[-1].append(value_139)
                                state._heap.poll()
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_141)
                                state._heap.poll()
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(True)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_128, value_140, value_142, value_143)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_145 = local_t2p_l2074_aa09c032c7_119
                                value_146 = value_145 + 1.0
                                local_t2p_l2074_aa09c032c7_119 = value_146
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
                try:
                    value_147 = local_t2p_l2071_b6da5a1728_87
                    value_148 = local_t2p_l2066_d5a66c5a64_35
                    value_149 = value_147 + value_148
                    local_t2p_l2076_9111a9729a_149 = value_149
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_151 = local_t2p_l2076_9111a9729a_149
                            value_152 = local_t2p_l2063_eb7db15486_26
                            value_153 = value_151 < value_152
                            value_154 = value_153
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_154:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_155 = local_t2p_l2062_97c7cb64ef_22.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_157 = local_t2p_l2076_9111a9729a_149
                                        local_t2p_l2077_098d73c45b_157 = value_157
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_159 = local_t2p_l2077_098d73c45b_157
                                    value_160 = value_159 == 0.0
                                    if value_160:
                                        value_161 = "0"
                                    else:
                                        value_162 = local_t2p_l2077_098d73c45b_157
                                        value_163 = _roots.keep(_t2p_float_text(value_162, 64, "Decimal"))
                                        value_161 = value_163
                                    value_164 = _roots.keep(value_161)
                                value_165 = "" + value_164
                                value_166 = value_165
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                _stmt_stack[-1].append(value_167)
                                state._heap.poll()
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(True)
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_156, value_168, value_169)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_171 = local_t2p_l2076_9111a9729a_149
                                value_172 = value_171 + 1.0
                                local_t2p_l2076_9111a9729a_149 = value_172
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
                value_173 = local_t2p_l2062_97c7cb64ef_22.get()
                _roots.operands[0].append(value_173)
                return value_173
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

_linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff = False
def fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff(state, local_t2p_l2142_9ddc4df635_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff"
    global _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_reflectConstructorCheck_2_c8786716ff = True
    with state._heap.frame(state, (local_t2p_l2142_9ddc4df635_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2142_9ddc4df635_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l2142_9ddc4df635_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._equal_e18b50ad06c684(value_6, value_7)
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l2142_9ddc4df635_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = state.global_t2p_rt_core_ts_arrayGlobalCache_14889____51c139ad2b.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                        value_9 = value_12
                    value_13 = value_9
                    if not value_9:
                        value_14 = local_t2p_l2142_9ddc4df635_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._equal_e18b50ad06c684(value_14, value_15)
                        value_13 = value_16
                    value_17 = value_13
                    if not value_13:
                        value_18 = local_t2p_l2142_9ddc4df635_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._equal_e18b50ad06c684(value_18, value_19)
                        value_17 = value_20
                    value_5 = value_17
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: this builtin constructor needs its original allocation protocol")
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
                        _stmt_stack[-1].append(value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_23 = local_t2p_l2142_9ddc4df635_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_24)
                if value_25:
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
                value_26 = local_t2p_l2142_9ddc4df635_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 != 7
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2142_9ddc4df635_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_30)
                        value_32 = value_31 + " is not a constructor"
                        value_33 = "" + value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_34)
                        _stmt_stack[-1].append(value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l2142_9ddc4df635_0.get()
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = (value_38._fields[5].get() if value_38._addressed & (1 << 5) else value_38._fields[5])
                value_40 = _storage._copy_1ace6f09ebc9cd(value_39, False)
                local_t2p_l2143_af3c324277_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2143_af3c324277_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2144_a848b50348_41 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l2143_af3c324277_40
                value_44 = _storage._read_tag_1ace6f09ebc9cd(value_43, _roots.operands[-1])
                value_45 = value_44 == 5
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2143_af3c324277_40
                        if value_46.tag != 5:
                            raise PortableFault(1, None)
                        value_47 = value_46.cells[3].get()
                        value_48 = value_47 == ""
                        value_49 = value_48
                        if not value_48:
                            value_50 = local_t2p_l2143_af3c324277_40
                            if value_50.tag != 5:
                                raise PortableFault(1, None)
                            value_51 = value_50.cells[3].get()
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_52)
                            value_54 = value_53 > 100.0
                            value_49 = value_54
                        if value_49:
                            _stmt_stack.append([])
                            try:
                                value_55 = _Cell("t2p: constructor diagnostics need original callable runtime text")
                                _stmt_stack[-1].append(value_55)
                                value_56 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_55)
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
                        value_57 = local_t2p_l2143_af3c324277_40
                        if value_57.tag != 5:
                            raise PortableFault(1, None)
                        value_58 = value_57.cells[3].get()
                        local_t2p_l2144_a848b50348_41 = value_58
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2143_af3c324277_40
                        value_60 = _storage._read_tag_1ace6f09ebc9cd(value_59, _roots.operands[-1])
                        value_61 = value_60 == 9
                        if value_61:
                            try:
                                value_62 = local_t2p_l2143_af3c324277_40
                                if value_62.tag != 9:
                                    raise PortableFault(1, None)
                                value_63 = value_62.cells[0].get()
                                value_64 = value_63 + "() { [native code] }"
                                value_65 = "function " + value_64
                                local_t2p_l2144_a848b50348_41 = value_65
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l2143_af3c324277_40
                                value_67 = _storage._read_tag_1ace6f09ebc9cd(value_66, _roots.operands[-1])
                                value_68 = value_67 == 3
                                if value_68:
                                    try:
                                        local_t2p_l2144_a848b50348_41 = "[object Array]"
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l2143_af3c324277_40
                                        value_70 = _storage._read_tag_1ace6f09ebc9cd(value_69, _roots.operands[-1])
                                        value_71 = value_70 == 0
                                        value_72 = value_71
                                        if value_71:
                                            value_73 = local_t2p_l2142_9ddc4df635_0.get()
                                            _stmt_stack[-1].append(value_73)
                                            if value_73.tag != 7:
                                                raise PortableFault(1, None)
                                            value_74 = value_73._read(0)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_77, value_81)
                                            value_72 = value_82
                                        if value_72:
                                            def value_83():
                                                nonlocal local_t2p_l2144_a848b50348_41
                                                try:
                                                    local_t2p_l2144_a848b50348_41 = "#<Object>"
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_83()
                                        else:
                                            def value_84():
                                                nonlocal local_t2p_l2144_a848b50348_41
                                                with _roots.heap.statement_context:
                                                    value_85 = _Cell("t2p: constructor diagnostics need original side-effect-free object inspection")
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_84()
                            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l2144_a848b50348_41
                value_88 = value_87 + " is not a constructor"
                value_89 = "" + value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_90)
                _stmt_stack[-1].append(value_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2 = False
def fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2(state, local_t2p_l2371_133c64f571_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2"
    global _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2 = True
    with state._heap.frame(state, (local_t2p_l2371_133c64f571_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2371_133c64f571_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("preventExtensions")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2372_3a7d05a3f5_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2372_3a7d05a3f5_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l2372_3a7d05a3f5_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l2373_178bcb7a1e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2373_178bcb7a1e_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2372_3a7d05a3f5_5
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                local_t2p_l2374_81b193bfd9_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2374_81b193bfd9_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2374_81b193bfd9_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("preventExtensions")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2375_4d6e20cb2e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2375_4d6e20cb2e_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2375_4d6e20cb2e_18
                value_21 = value_20.tag
                value_22 = value_21 == 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2373_178bcb7a1e_9
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6(state, value_24)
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
                value_26 = local_t2p_l2375_4d6e20cb2e_18
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2374_81b193bfd9_13
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l2373_178bcb7a1e_9
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l2376_82adad8ebe_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l2376_82adad8ebe_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_27, value_29, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                value_40 = not (value_39)
                if value_40:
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
                value_41 = local_t2p_l2373_178bcb7a1e_9
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_42)
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("'preventExtensions' on proxy: trap returned truish but the proxy target is extensible")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_44)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88 = False
def fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_269776____a04332ac88 = True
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
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0 = False
def fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271017____cdcd04efb0 = True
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
                value_3 = _Cell("push")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0 = False
def fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271469____1d52fc1db0 = True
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
                value_3 = _Cell("flatMap")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c = False
def fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271698____bbb5dead3c = True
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
                value_3 = _Cell("findIndex")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFindIndex_204047____abb315f8a8), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c = False
def fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c = True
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
                value_3 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670), (state, ))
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

_linked_fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4 = False
def fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4(state, local_t2p_l2444_e63c9e0969_0, local_t2p_l2445_cfae4eb089_1):
    "Generated function: fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4"
    global _linked_fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4 = True
    with state._heap.frame(state, (local_t2p_l2444_e63c9e0969_0, local_t2p_l2445_cfae4eb089_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2444_e63c9e0969_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("entries")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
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
                value_7 = local_t2p_l2444_e63c9e0969_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("set-entries")
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f.get()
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

_linked_fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc = False
def fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc"
    global _linked_fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc = True
    with state._heap.frame(state, (local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2504_d6031db121_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2505_1c3aa28386_1.get()
                        value_7 = local_t2p_l2504_d6031db121_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7.tag != 4:
                            raise PortableFault(1, None)
                        value_8 = value_7._read(0)
                        value_9 = len(value_8)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = value_6 < value_11
                        if value_12:
                            value_14 = local_t2p_l2505_1c3aa28386_1.get()
                            value_13 = value_14
                        else:
                            value_15 = -(1.0)
                            value_13 = value_15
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
            with _roots.heap.statement_context:
                value_16 = local_t2p_l2504_d6031db121_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l2504_d6031db121_0.get()
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                            value_23 = _storage._copy_1ace6f09ebc9cd(value_22, False)
                            local_t2p_l2506_34ed1a4d15_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l2506_34ed1a4d15_23)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l2506_34ed1a4d15_23
                            value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                            value_27 = value_26 == 26
                            if value_27:
                                with _roots.heap.scope_context:
                                    try:
                                        value_28 = local_t2p_l2506_34ed1a4d15_23
                                        if value_28.tag != 26:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.cells[0].get()
                                        local_t2p_l2507_bb95c5d350_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l2507_bb95c5d350_29)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_31 = None
                                        try:
                                            value_33 = local_t2p_l2507_bb95c5d350_29
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_32 = value_34
                                        except PortableFault as value_35:
                                            value_31 = value_35
                                            value_32 = None
                                        if value_31 is not None:
                                            raise value_31
                                        value_32._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l2507_bb95c5d350_29
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l2507_bb95c5d350_29
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = _Vector([], 0)
                                                    local_t2p_l2508_dd3d0ef52f_45 = _roots.bind(_Cell(value_45))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_47 = _roots.keep(local_t2p_l2508_dd3d0ef52f_45)
                                                value_48 = value_47
                                            return value_48
                                        value_49 = _roots.keep(value_44())
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_39, value_43, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l2509_1ef07e09bb_51 = _roots.bind(_Cell(value_51))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l2509_1ef07e09bb_51.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = value_53.tag
                                        value_55 = value_54 != 7
                                        if value_55:
                                            def value_56():
                                                _stmt_stack.append([])
                                                try:
                                                    value_57 = local_t2p_l2509_1ef07e09bb_51.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_58)
                                                    value_60 = value_59 + " is not an object"
                                                    value_61 = "Iterator result " + value_60
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_62)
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
                                                _stmt_stack.append([])
                                                try:
                                                    value_64 = -(1.0)
                                                    return (value_64,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_56()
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
                                        value_65 = local_t2p_l2509_1ef07e09bb_51.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell("done")
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                                        if value_70:
                                            def value_71():
                                                _stmt_stack.append([])
                                                try:
                                                    value_72 = -(1.0)
                                                    return (value_72,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_71()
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
                                    try:
                                        value_73 = None
                                        try:
                                            value_75 = local_t2p_l2507_bb95c5d350_29
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_74 = value_76
                                        except PortableFault as value_77:
                                            value_73 = value_77
                                            value_74 = None
                                        value_78 = local_t2p_l2509_1ef07e09bb_51.get()
                                        if value_73 is not None:
                                            raise value_73
                                        value_74._cell(2).value = value_78
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_79 = None
                                        try:
                                            value_81 = local_t2p_l2507_bb95c5d350_29
                                            if value_81 is None:
                                                raise PortableFault(1, None)
                                            value_82 = value_81.get()
                                            value_80 = value_82
                                        except PortableFault as value_83:
                                            value_79 = value_83
                                            value_80 = None
                                        if value_79 is not None:
                                            raise value_79
                                        value_80._cell(3).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_84 = local_t2p_l2505_1c3aa28386_1.get()
                                        return value_84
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
                            value_85 = local_t2p_l2506_34ed1a4d15_23
                            value_86 = _storage._read_tag_1ace6f09ebc9cd(value_85, _roots.operands[-1])
                            value_87 = value_86 == 3
                            if value_87:
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2505_1c3aa28386_1.get()
                                    value_89 = local_t2p_l2506_34ed1a4d15_23
                                    if value_89.tag != 3:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.cells[2].get()
                                    _stmt_stack[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                                    value_93 = value_88 < value_92
                                    if value_93:
                                        value_95 = local_t2p_l2505_1c3aa28386_1.get()
                                        value_94 = value_95
                                    else:
                                        value_96 = -(1.0)
                                        value_94 = value_96
                                    return value_94
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_97 = local_t2p_l2506_34ed1a4d15_23
                            value_98 = _storage._read_tag_1ace6f09ebc9cd(value_97, _roots.operands[-1])
                            value_99 = value_98 == 17
                            value_100 = value_99
                            if not value_99:
                                value_101 = local_t2p_l2506_34ed1a4d15_23
                                value_102 = _storage._read_tag_1ace6f09ebc9cd(value_101, _roots.operands[-1])
                                value_103 = value_102 == 18
                                value_100 = value_103
                            if value_100:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_104 = local_t2p_l2506_34ed1a4d15_23
                                        value_105 = _storage._read_tag_1ace6f09ebc9cd(value_104, _roots.operands[-1])
                                        value_106 = value_105 == 17
                                        if value_106:
                                            value_108 = local_t2p_l2506_34ed1a4d15_23
                                            if value_108.tag != 17:
                                                raise PortableFault(1, None)
                                            value_109 = value_108.cells[0].get()
                                            _stmt_stack[-1].append(value_109)
                                            value_107 = value_109
                                        else:
                                            value_110 = local_t2p_l2504_d6031db121_0.get()
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setData_287068____6088e13b22(state, value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_107 = value_112
                                        local_t2p_l2510_bf52f78d02_112 = _roots.bind(_Cell(value_107))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_114():
                                            try:
                                                value_115 = local_t2p_l2505_1c3aa28386_1.get()
                                                local_t2p_l2511_967afc32c6_115 = value_115
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_117 = local_t2p_l2511_967afc32c6_115
                                                        value_118 = local_t2p_l2510_bf52f78d02_112.get()
                                                        if value_118 is None:
                                                            raise PortableFault(1, None)
                                                        value_119 = value_118.get()
                                                        value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                                        if value_120 is None:
                                                            raise PortableFault(1, None)
                                                        value_121 = value_120.get()
                                                        value_122 = len(value_121.cells)
                                                        value_123 = int(value_122) & ((1 << 64) - 1)
                                                        value_124 = float(value_123)
                                                        value_125 = value_117 < value_124
                                                        value_126 = value_125
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_126:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_127 = local_t2p_l2510_bf52f78d02_112.get()
                                                            _stmt_stack[-1].append(value_127)
                                                            if value_127 is None:
                                                                raise PortableFault(1, None)
                                                            value_128 = value_127.get()
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = (value_128._fields[2].get() if value_128._addressed & (1 << 2) else value_128._fields[2])
                                                            _stmt_stack[-1].append(value_129)
                                                            if value_129 is None:
                                                                raise PortableFault(1, None)
                                                            value_130 = value_129.get()
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = local_t2p_l2511_967afc32c6_115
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
                                                            if value_134:
                                                                with _roots.heap.statement_context:
                                                                    value_135 = local_t2p_l2511_967afc32c6_115
                                                                    return (value_135,)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_136 = local_t2p_l2511_967afc32c6_115
                                                            value_137 = value_136 + 1.0
                                                            local_t2p_l2511_967afc32c6_115 = value_137
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        _forwarded = value_114()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    try:
                                        value_138 = -(1.0)
                                        return value_138
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l2504_d6031db121_0.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_140)
                value_142 = value_141 + " is not iterable"
                value_143 = "" + value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_144)
                _stmt_stack[-1].append(value_145)
            except (_Return, _Thrown) as _stmt_error:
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
                value_146 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868 = False
def fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868(state, local_t2p_l2621_c967de8961_0, local_t2p_l2622_3b5bba7ef5_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868"
    global _linked_fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_weakSetCall_300326____0199c34868 = True
    with state._heap.frame(state, (local_t2p_l2621_c967de8961_0, local_t2p_l2622_3b5bba7ef5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakSet requires 'new'")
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

_linked_fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a = False
def fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a(state, local_t2p_l2645_da16324bab_0, local_t2p_l2646_8ecc23b773_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a"
    global _linked_fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a = True
    with state._heap.frame(state, (local_t2p_l2645_da16324bab_0, local_t2p_l2646_8ecc23b773_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2645_da16324bab_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2646_8ecc23b773_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_4, value_6)
                local_t2p_l2647_a934dd05c8_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2647_a934dd05c8_7
                value_10 = value_9 < 0.0
                if value_10:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l2645_da16324bab_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_12 = value_16
                except PortableFault as value_17:
                    value_11 = value_17
                    value_12 = None
                value_18 = local_t2p_l2647_a934dd05c8_7
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_11 is not None:
                    raise value_11
                if value_20 < 0 or value_20 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_12.cells[value_20].value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l2645_da16324bab_0.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_22 = value_26
                except PortableFault as value_27:
                    value_21 = value_27
                    value_22 = None
                value_28 = local_t2p_l2647_a934dd05c8_7
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_21 is not None:
                    raise value_21
                if value_30 < 0 or value_30 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_22.cells[value_30].value = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l2645_da16324bab_0.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_33 = value_37
                except PortableFault as value_38:
                    value_32 = value_38
                    value_33 = None
                value_39 = local_t2p_l2647_a934dd05c8_7
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_32 is not None:
                    raise value_32
                if value_41 < 0 or value_41 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_33.cells[value_41].value = value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = None
                try:
                    value_45 = local_t2p_l2645_da16324bab_0.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l2645_da16324bab_0.get()
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                value_51 = value_50 - 1.0
                if value_43 is not None:
                    raise value_43
                value_44._cell(3).value = value_51
            finally:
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

_linked_fn_t2p_rt_core_ts_setHas_308266____bce29d605b = False
def fn_t2p_rt_core_ts_setHas_308266____bce29d605b(state, local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1):
    "Generated function: fn_t2p_rt_core_ts_setHas_308266____bce29d605b"
    global _linked_fn_t2p_rt_core_ts_setHas_308266____bce29d605b, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_setHas_308266____bce29d605b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_setHas_308266____bce29d605b = True
    with state._heap.frame(state, (local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2701_0416e5801a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("has")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2702_74a5f46753_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_7, value_12)
                value_14 = value_13 >= 0.0
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070 = False
def fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070(state, local_t2p_l2855_6f52219a3d_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_189306d070 = True
    with state._heap.frame(state, (local_t2p_l2855_6f52219a3d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2855_6f52219a3d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l2856_5d0ed34e59_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l2856_5d0ed34e59_4)
                    value_7 = value_6
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9(state, value_3, value_8)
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

_linked_fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c = False
def fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c(state, local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectPrototypeGet_325290_f13f047c4c = True
    with state._heap.frame(state, (local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1,)) as _roots:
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
                    try:
                        value_5 = local_t2p_l2864_eb82e885b4_0.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l2866_fc3f3a72d8_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2866_fc3f3a72d8_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, value_4, value_11)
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

_linked_fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70 = False
def fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70(state, local_t2p_l2978_0c2ec2ebfe_0, local_t2p_l2979_e598ed5474_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70"
    global _linked_fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70 = True
    with state._heap.frame(state, (local_t2p_l2978_0c2ec2ebfe_0, local_t2p_l2979_e598ed5474_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2979_e598ed5474_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2980_0caf4e797e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2980_0caf4e797e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2980_0caf4e797e_6
                value_9 = value_8.tag
                value_10 = value_9 == 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2980_0caf4e797e_6
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_13)
                    value_11 = value_14
                value_15 = value_11
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c = False
def fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c(state, local_t2p_l3075_6087d86eba_0, local_t2p_l3076_2d7ffab9e3_1, local_t2p_l3077_38f4d7bd52_2):
    "Generated function: fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c"
    global _linked_fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c = True
    with state._heap.frame(state, (local_t2p_l3075_6087d86eba_0, local_t2p_l3076_2d7ffab9e3_1, local_t2p_l3077_38f4d7bd52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3077_38f4d7bd52_2.get()
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l3076_2d7ffab9e3_1.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 6
                    value_5 = value_8
                value_9 = value_5
                if value_5:
                    value_10 = local_t2p_l3076_2d7ffab9e3_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell("iterator")
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_11, value_14)
                    value_9 = value_15
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3075_6087d86eba_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = value_16.tag
                        value_18 = value_17 == 1
                        if value_18:
                            value_19 = "object null"
                        else:
                            value_19 = "undefined"
                        value_20 = value_19 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_21 = "" + value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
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
                value_24 = local_t2p_l3076_2d7ffab9e3_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131(state, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l3078_560962236a_26 = value_26
                _roots.scopes[-1].append(local_t2p_l3078_560962236a_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l3078_560962236a_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = not (value_30)
                if value_31:
                    value_32 = ""
                else:
                    value_33 = local_t2p_l3077_38f4d7bd52_2.get()
                    if value_33:
                        value_35 = local_t2p_l3078_560962236a_26
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        value_38 = value_37 + "')"
                        value_39 = " (reading '" + value_38
                        value_34 = value_39
                    else:
                        value_40 = local_t2p_l3078_560962236a_26
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                        value_43 = value_42 + "')"
                        value_44 = " (setting '" + value_43
                        value_34 = value_44
                    value_32 = value_34
                local_t2p_l3079_26785843ae_44 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l3077_38f4d7bd52_2.get()
                if value_46:
                    value_47 = "read"
                else:
                    value_47 = "set"
                value_48 = value_47 + " properties of "
                value_49 = "Cannot " + value_48
                value_50 = local_t2p_l3075_6087d86eba_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_51)
                value_53 = value_52 + ""
                value_54 = local_t2p_l3079_26785843ae_44
                value_55 = value_54 + ""
                value_56 = value_53 + value_55
                value_57 = value_49 + value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca = False
def fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, local_t2p_l3104_9f7f2b62e2_0, local_t2p_l3105_6e629efb99_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca"
    global _linked_fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca = True
    with state._heap.frame(state, (local_t2p_l3104_9f7f2b62e2_0, local_t2p_l3105_6e629efb99_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3105_6e629efb99_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l3104_9f7f2b62e2_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 7
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l3104_9f7f2b62e2_0.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11.tag != 7:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                    value_16 = value_15 == 33
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3104_9f7f2b62e2_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l3105_6e629efb99_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 3:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_18, value_21)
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l3104_9f7f2b62e2_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3104_9f7f2b62e2_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3105_6e629efb99_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_30)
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

_linked_fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa = False
def fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1):
    "Generated function: fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa"
    global _linked_fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa, unit_232313f05355, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa = True
    with state._heap.frame(state, (local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3149_b822c2e052_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3150_e6c8b2b259_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3150_e6c8b2b259_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3150_e6c8b2b259_6
                value_9 = value_8.tag
                value_10 = value_9 == 0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l3150_e6c8b2b259_6
                    value_13 = value_12.tag
                    value_14 = value_13 == 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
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
                value_16 = local_t2p_l3150_e6c8b2b259_6
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    try:
                        value_19 = local_t2p_l3150_e6c8b2b259_6
                        _roots.operands[0].append(value_19)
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
                value_20 = local_t2p_l3150_e6c8b2b259_6
                value_21 = value_20.tag
                value_22 = value_21 == 6
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l3150_e6c8b2b259_6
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("t2p: Object constructor primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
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

_linked_fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc = False
def fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc(state, local_t2p_l3151_dfbaa1d4ad_0, local_t2p_l3152_f7d00e373d_1):
    "Generated function: fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc"
    global _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSloppyReceiver_359121___b86dfccbfc = True
    with state._heap.frame(state, (local_t2p_l3151_dfbaa1d4ad_0, local_t2p_l3152_f7d00e373d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3151_dfbaa1d4ad_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3151_dfbaa1d4ad_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l3152_f7d00e373d_1.get()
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
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3151_dfbaa1d4ad_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    try:
                        value_14 = local_t2p_l3151_dfbaa1d4ad_0.get()
                        _roots.operands[0].append(value_14)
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
                value_15 = local_t2p_l3151_dfbaa1d4ad_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 4
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: a sloppy function called on a string needs its String exotic object")
                        _stmt_stack[-1].append(value_18)
                        value_19 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3151_dfbaa1d4ad_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa(state, value_21)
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

_linked_fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185 = False
def fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, local_t2p_l3194_6a413ece88_0, local_t2p_l3195_833c4616c9_1):
    "Generated function: fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185"
    global _linked_fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185 = True
    with state._heap.frame(state, (local_t2p_l3194_6a413ece88_0, local_t2p_l3195_833c4616c9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3194_6a413ece88_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_4)
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3195_833c4616c9_1.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_9)
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Rem")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l3194_6a413ece88_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3195_833c4616c9_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915(state, value_12, value_14, value_16)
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
                value_18 = local_t2p_l3194_6a413ece88_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_19)
                value_21 = local_t2p_l3195_833c4616c9_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_22)
                if value_23 == 0.0:
                    value_24 = float('nan')
                else:
                    try:
                        value_24 = math.fmod(value_20, value_23)
                    except ValueError:
                        value_24 = float('nan')
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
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

_linked_fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49 = False
def fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49(state, local_t2p_l3245_dbf40dde5a_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49"
    global _linked_fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49, unit_73e301235121, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsParseFloat_372413____35d0f96b49 = True
    with state._heap.frame(state, (local_t2p_l3245_dbf40dde5a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3245_dbf40dde5a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l3246_930081bc08_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l3246_930081bc08_5)
                    value_8 = value_7
                local_t2p_l3247_7657c92deb_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3247_7657c92deb_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3248_bc24b03d78_9 = 0.0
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
                        value_11 = local_t2p_l3248_bc24b03d78_9
                        value_12 = local_t2p_l3247_7657c92deb_8
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_11 < value_16
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l3247_7657c92deb_8
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l3248_bc24b03d78_9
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
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_25)
                            value_18 = value_26
                        value_27 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l3248_bc24b03d78_9
                            value_29 = value_28 + 1.0
                            local_t2p_l3248_bc24b03d78_9 = value_29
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
                value_30 = local_t2p_l3248_bc24b03d78_9
                local_t2p_l3249_def8bdce5f_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l3249_def8bdce5f_30
                value_33 = local_t2p_l3247_7657c92deb_8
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
                    value_40 = local_t2p_l3247_7657c92deb_8
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3249_def8bdce5f_30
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
                        value_48 = local_t2p_l3247_7657c92deb_8
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l3249_def8bdce5f_30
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
                    try:
                        value_55 = local_t2p_l3249_def8bdce5f_30
                        value_56 = value_55 + 1.0
                        local_t2p_l3249_def8bdce5f_30 = value_56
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
                value_57 = local_t2p_l3247_7657c92deb_8
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3249_def8bdce5f_30
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3249_def8bdce5f_30
                value_62 = value_61 + 8.0
                value_63 = local_t2p_l3247_7657c92deb_8
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = len(value_64.cells)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = float(value_66)
                value_68 = value_62 <= value_67
                if value_68:
                    value_70 = local_t2p_l3249_def8bdce5f_30
                    value_71 = value_70 + 8.0
                    value_69 = value_71
                else:
                    value_72 = local_t2p_l3247_7657c92deb_8
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_69 = value_76
                value_77 = _Cell(value_69)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("Infinity")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69(state, value_58, value_60, value_77, value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l3247_7657c92deb_8
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l3248_bc24b03d78_9
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_84 < 0 or value_84 >= len(value_81.cells):
                            raise PortableFault(1, None)
                        value_85 = value_81.cells[value_84].get()
                        value_86 = value_85 == 45.0
                        if value_86:
                            value_88 = -(1.0)
                            if 0.0 == 0.0:
                                value_89 = float('nan') if value_88 == 0.0 or math.isnan(value_88) else math.copysign(float('inf'), value_88 * math.copysign(1.0, 0.0))
                            else:
                                value_89 = value_88 / 0.0
                            value_87 = value_89
                        else:
                            if 0.0 == 0.0:
                                value_90 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                            else:
                                value_90 = 1.0 / 0.0
                            value_87 = value_90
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
                value_91 = local_t2p_l3249_def8bdce5f_30
                local_t2p_l3250_07b3ddc1e1_91 = value_91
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
                        value_93 = local_t2p_l3249_def8bdce5f_30
                        value_94 = local_t2p_l3247_7657c92deb_8
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = len(value_95.cells)
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        value_99 = value_93 < value_98
                        value_100 = value_99
                        if value_99:
                            value_101 = local_t2p_l3247_7657c92deb_8
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l3249_def8bdce5f_30
                            value_104 = value_103
                            if math.isnan(value_104):
                                value_104 = 0
                            elif math.isinf(value_104):
                                value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                            else:
                                value_104 = int(value_104)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            if value_105 < 0 or value_105 >= len(value_102.cells):
                                raise PortableFault(1, None)
                            value_106 = value_102.cells[value_105].get()
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_107)
                            value_100 = value_108
                        value_109 = value_100
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_109:
                        break
                    try:
                        try:
                            value_110 = local_t2p_l3249_def8bdce5f_30
                            value_111 = value_110 + 1.0
                            local_t2p_l3249_def8bdce5f_30 = value_111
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
                value_112 = local_t2p_l3249_def8bdce5f_30
                local_t2p_l3251_10fe7ea290_112 = value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l3249_def8bdce5f_30
                value_115 = local_t2p_l3247_7657c92deb_8
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = len(value_116.cells)
                value_118 = int(value_117) & ((1 << 64) - 1)
                value_119 = float(value_118)
                value_120 = value_114 < value_119
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l3247_7657c92deb_8
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l3249_def8bdce5f_30
                    value_125 = value_124
                    if math.isnan(value_125):
                        value_125 = 0
                    elif math.isinf(value_125):
                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                    else:
                        value_125 = int(value_125)
                    value_126 = int(value_125) & ((1 << 64) - 1)
                    if value_126 < 0 or value_126 >= len(value_123.cells):
                        raise PortableFault(1, None)
                    value_127 = value_123.cells[value_126].get()
                    value_128 = value_127 == 46.0
                    value_121 = value_128
                if value_121:
                    try:
                        value_129 = local_t2p_l3249_def8bdce5f_30
                        value_130 = value_129 + 1.0
                        local_t2p_l3249_def8bdce5f_30 = value_130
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
                                value_131 = local_t2p_l3249_def8bdce5f_30
                                value_132 = local_t2p_l3247_7657c92deb_8
                                if value_132 is None:
                                    raise PortableFault(1, None)
                                value_133 = value_132.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = len(value_133.cells)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                value_136 = float(value_135)
                                value_137 = value_131 < value_136
                                value_138 = value_137
                                if value_137:
                                    value_139 = local_t2p_l3247_7657c92deb_8
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l3249_def8bdce5f_30
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_140.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_140.cells[value_143].get()
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_145)
                                    value_138 = value_146
                                value_147 = value_138
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_147:
                                break
                            try:
                                try:
                                    value_148 = local_t2p_l3249_def8bdce5f_30
                                    value_149 = value_148 + 1.0
                                    local_t2p_l3249_def8bdce5f_30 = value_149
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
                        value_150 = local_t2p_l3249_def8bdce5f_30
                        value_151 = local_t2p_l3250_07b3ddc1e1_91
                        value_152 = value_151 + 1.0
                        value_153 = value_150 > value_152
                        value_154 = value_153
                        if not value_153:
                            value_155 = local_t2p_l3251_10fe7ea290_112
                            value_156 = local_t2p_l3250_07b3ddc1e1_91
                            value_157 = value_155 > value_156
                            value_154 = value_157
                        if value_154:
                            try:
                                value_158 = local_t2p_l3249_def8bdce5f_30
                                local_t2p_l3251_10fe7ea290_112 = value_158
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
                value_159 = local_t2p_l3251_10fe7ea290_112
                value_160 = local_t2p_l3250_07b3ddc1e1_91
                value_161 = value_159 == value_160
                value_162 = value_161
                if not value_161:
                    value_163 = local_t2p_l3251_10fe7ea290_112
                    value_164 = local_t2p_l3250_07b3ddc1e1_91
                    value_165 = value_164 + 1.0
                    value_166 = value_163 == value_165
                    value_167 = value_166
                    if value_166:
                        value_168 = local_t2p_l3247_7657c92deb_8
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l3250_07b3ddc1e1_91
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
                        value_174 = value_173 == 46.0
                        value_167 = value_174
                    value_162 = value_167
                if value_162:
                    try:
                        if 0.0 == 0.0:
                            value_175 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_175 = 0.0 / 0.0
                        return value_175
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
                value_176 = local_t2p_l3251_10fe7ea290_112
                value_177 = local_t2p_l3247_7657c92deb_8
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                value_182 = value_176 < value_181
                value_183 = value_182
                if value_182:
                    value_184 = local_t2p_l3247_7657c92deb_8
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184.get()
                    _stmt_stack[-1].append(value_185)
                    value_186 = local_t2p_l3251_10fe7ea290_112
                    value_187 = value_186
                    if math.isnan(value_187):
                        value_187 = 0
                    elif math.isinf(value_187):
                        value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                    else:
                        value_187 = int(value_187)
                    value_188 = int(value_187) & ((1 << 64) - 1)
                    if value_188 < 0 or value_188 >= len(value_185.cells):
                        raise PortableFault(1, None)
                    value_189 = value_185.cells[value_188].get()
                    value_190 = value_189 == 101.0
                    value_191 = value_190
                    if not value_190:
                        value_192 = local_t2p_l3247_7657c92deb_8
                        if value_192 is None:
                            raise PortableFault(1, None)
                        value_193 = value_192.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l3251_10fe7ea290_112
                        value_195 = value_194
                        if math.isnan(value_195):
                            value_195 = 0
                        elif math.isinf(value_195):
                            value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                        else:
                            value_195 = int(value_195)
                        value_196 = int(value_195) & ((1 << 64) - 1)
                        if value_196 < 0 or value_196 >= len(value_193.cells):
                            raise PortableFault(1, None)
                        value_197 = value_193.cells[value_196].get()
                        value_198 = value_197 == 69.0
                        value_191 = value_198
                    value_183 = value_191
                if value_183:
                    try:
                        value_199 = local_t2p_l3251_10fe7ea290_112
                        value_200 = value_199 + 1.0
                        local_t2p_l3252_199b5cb9bc_200 = value_200
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l3252_199b5cb9bc_200
                        value_203 = local_t2p_l3247_7657c92deb_8
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = len(value_204.cells)
                        value_206 = int(value_205) & ((1 << 64) - 1)
                        value_207 = float(value_206)
                        value_208 = value_202 < value_207
                        value_209 = value_208
                        if value_208:
                            value_210 = local_t2p_l3247_7657c92deb_8
                            if value_210 is None:
                                raise PortableFault(1, None)
                            value_211 = value_210.get()
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l3252_199b5cb9bc_200
                            value_213 = value_212
                            if math.isnan(value_213):
                                value_213 = 0
                            elif math.isinf(value_213):
                                value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                            else:
                                value_213 = int(value_213)
                            value_214 = int(value_213) & ((1 << 64) - 1)
                            if value_214 < 0 or value_214 >= len(value_211.cells):
                                raise PortableFault(1, None)
                            value_215 = value_211.cells[value_214].get()
                            value_216 = value_215 == 43.0
                            value_217 = value_216
                            if not value_216:
                                value_218 = local_t2p_l3247_7657c92deb_8
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l3252_199b5cb9bc_200
                                value_221 = value_220
                                if math.isnan(value_221):
                                    value_221 = 0
                                elif math.isinf(value_221):
                                    value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                else:
                                    value_221 = int(value_221)
                                value_222 = int(value_221) & ((1 << 64) - 1)
                                if value_222 < 0 or value_222 >= len(value_219.cells):
                                    raise PortableFault(1, None)
                                value_223 = value_219.cells[value_222].get()
                                value_224 = value_223 == 45.0
                                value_217 = value_224
                            value_209 = value_217
                        if value_209:
                            try:
                                value_225 = local_t2p_l3252_199b5cb9bc_200
                                value_226 = value_225 + 1.0
                                local_t2p_l3252_199b5cb9bc_200 = value_226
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
                        value_227 = local_t2p_l3252_199b5cb9bc_200
                        local_t2p_l3253_937408518c_227 = value_227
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
                                value_229 = local_t2p_l3252_199b5cb9bc_200
                                value_230 = local_t2p_l3247_7657c92deb_8
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = len(value_231.cells)
                                value_233 = int(value_232) & ((1 << 64) - 1)
                                value_234 = float(value_233)
                                value_235 = value_229 < value_234
                                value_236 = value_235
                                if value_235:
                                    value_237 = local_t2p_l3247_7657c92deb_8
                                    if value_237 is None:
                                        raise PortableFault(1, None)
                                    value_238 = value_237.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = local_t2p_l3252_199b5cb9bc_200
                                    value_240 = value_239
                                    if math.isnan(value_240):
                                        value_240 = 0
                                    elif math.isinf(value_240):
                                        value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                    else:
                                        value_240 = int(value_240)
                                    value_241 = int(value_240) & ((1 << 64) - 1)
                                    if value_241 < 0 or value_241 >= len(value_238.cells):
                                        raise PortableFault(1, None)
                                    value_242 = value_238.cells[value_241].get()
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_243)
                                    value_236 = value_244
                                value_245 = value_236
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_245:
                                break
                            try:
                                try:
                                    value_246 = local_t2p_l3252_199b5cb9bc_200
                                    value_247 = value_246 + 1.0
                                    local_t2p_l3252_199b5cb9bc_200 = value_247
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
                        value_248 = local_t2p_l3252_199b5cb9bc_200
                        value_249 = local_t2p_l3253_937408518c_227
                        value_250 = value_248 > value_249
                        if value_250:
                            try:
                                value_251 = local_t2p_l3252_199b5cb9bc_200
                                local_t2p_l3251_10fe7ea290_112 = value_251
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
                value_252 = local_t2p_l3247_7657c92deb_8
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252.get()
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l3248_bc24b03d78_9
                value_255 = value_254
                if math.isnan(value_255):
                    value_255 = 0
                elif math.isinf(value_255):
                    value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                else:
                    value_255 = int(value_255)
                value_256 = int(value_255) & ((1 << 64) - 1)
                value_257 = local_t2p_l3251_10fe7ea290_112
                value_258 = value_257
                if math.isnan(value_258):
                    value_258 = 0
                elif math.isinf(value_258):
                    value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                else:
                    value_258 = int(value_258)
                value_259 = int(value_258) & ((1 << 64) - 1)
                if value_256 < 0 or value_259 < value_256 or value_259 > len(value_253.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_260 = _roots.keep(bytearray())
                for value_261 in range(value_256, value_259):
                    value_262 = _roots.keep(value_253.cells[value_261].get())
                    if not (0 <= value_262 <= 65535) or int(value_262) != value_262:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_263 = int(value_262)
                    value_260.append(value_263 & 255)
                    value_260.append(value_263 >> 8)
                try:
                    value_264 = value_260.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_264):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_265 = float(value_264)
                return value_265
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_twoSum_378541____b7cf429410 = False
def fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1):
    "Generated function: fn_t2p_rt_core_ts_twoSum_378541____b7cf429410"
    global _linked_fn_t2p_rt_core_ts_twoSum_378541____b7cf429410, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_twoSum_378541____b7cf429410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_twoSum_378541____b7cf429410 = True
    with state._heap.frame(state, (local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3314_2cf82e7b8c_0.get()
                value_4 = local_t2p_l3315_861362f56d_1.get()
                value_5 = value_3 + value_4
                local_t2p_l3316_a145409be9_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l3316_a145409be9_5
                value_8 = local_t2p_l3314_2cf82e7b8c_0.get()
                value_9 = value_7 - value_8
                local_t2p_l3317_e2ce9b9b63_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l3316_a145409be9_5
                        value_12 = local_t2p_l3314_2cf82e7b8c_0.get()
                        value_13 = local_t2p_l3316_a145409be9_5
                        value_14 = local_t2p_l3317_e2ce9b9b63_9
                        value_15 = value_13 - value_14
                        value_16 = value_12 - value_15
                        value_17 = local_t2p_l3315_861362f56d_1.get()
                        value_18 = local_t2p_l3317_e2ce9b9b63_9
                        value_19 = value_17 - value_18
                        value_20 = value_16 + value_19
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_378423____0e3bacee86(value_11, value_20)
                        local_t2p_l3318_b6e4c7e105_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l3318_b6e4c7e105_21)
                    value_24 = value_23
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

_linked_fn_t2p_rt_core_ts_mathPow_382940____7613130750 = False
def fn_t2p_rt_core_ts_mathPow_382940____7613130750(state, local_t2p_l3379_48cb190f7e_0, local_t2p_l3380_1cb33f4ac3_1):
    "Generated function: fn_t2p_rt_core_ts_mathPow_382940____7613130750"
    global _linked_fn_t2p_rt_core_ts_mathPow_382940____7613130750, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_mathPow_382940____7613130750:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_mathPow_382940____7613130750 = True
    with state._heap.frame(state, (local_t2p_l3379_48cb190f7e_0, local_t2p_l3380_1cb33f4ac3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3380_1cb33f4ac3_1.get()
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
                local_t2p_l3381_f96a8287c5_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3380_1cb33f4ac3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_14)
                local_t2p_l3382_7dea389c6c_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3381_f96a8287c5_8
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3382_7dea389c6c_15
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_power_382289____5def2a0508(state, value_18, value_20)
                value_22 = value_21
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

_linked_fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78 = False
def fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78"
    global _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_390022____2a71fdde78 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isNaN")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9.value = value_9
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_10 = state.global_t2p_rt_core_ts_isNaNCache_15266____00028525a9.get()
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

_linked_fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f = False
def fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f(state, local_t2p_l3437_6e9effaa11_0, local_t2p_l3438_7e72767801_1):
    "Generated function: fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f"
    global _linked_fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f = True
    with state._heap.frame(state, (local_t2p_l3437_6e9effaa11_0, local_t2p_l3438_7e72767801_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3437_6e9effaa11_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Number construction needs an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
                    value_10 = local_t2p_l3437_6e9effaa11_0.get()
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
                value_16 = local_t2p_l3438_7e72767801_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0(state, value_15, value_17)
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

_linked_fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2 = False
def fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, local_t2p_l3471_cc85743ba9_0):
    "Generated function: fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2"
    global _linked_fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2, unit_232313f05355, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2 = True
    with state._heap.frame(state, (local_t2p_l3471_cc85743ba9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3471_cc85743ba9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3471_cc85743ba9_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_10)
                        value_12 = "Cannot destructure '" + value_11
                        value_13 = local_t2p_l3471_cc85743ba9_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_14)
                        value_16 = value_15 + "."
                        value_17 = "' as it is " + value_16
                        value_18 = value_12 + value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_19)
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
                value_21 = local_t2p_l3471_cc85743ba9_0.get()
                _roots.operands[0].append(value_21)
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

def fn_t2p_rt_core_ts_t2p_static_fn_73192____a2e41e54e4(state, local_t2p_l3549_ce3a1af4fc_0, local_t2p_l3550_609913fe4d_1, local_t2p_l3551_4f9f5f909a_2, local_t2p_l3552_4dad09ffde_3, local_t2p_l3553_e54d6aaa1b_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_73192____a2e41e54e4"
    with state._heap.frame(state, (local_t2p_l3549_ce3a1af4fc_0, local_t2p_l3550_609913fe4d_1, local_t2p_l3551_4f9f5f909a_2, local_t2p_l3552_4dad09ffde_3, local_t2p_l3553_e54d6aaa1b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3549_ce3a1af4fc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3552_4dad09ffde_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3553_e54d6aaa1b_4.get()
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1 = False
def fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1(state):
    "Generated function: fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1"
    global _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1449_61bfac2ad1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3 = False
def fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3(state):
    "Generated function: fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3"
    global _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_92c7dc44c3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca = False
def fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca(state):
    "Generated function: fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca"
    global _linked_fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackGetter_106710___init_6623d535ca = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba = False
def fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba(state):
    "Generated function: fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba"
    global _linked_fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolPrototype_115615____1e33c292ba = True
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

def fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____10097c328e(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____10097c328e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1073741824.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101 = False
def fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_269834_done___ini_f2b9543101 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_269834____265dcdbc65(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a = False
def fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_270743_done___ini_d8b28a214a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760 = False
def fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_270917_done___ini_5929649760 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_270917____07e318d9ed(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e = False
def fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272159_done___ini_3470f7d52e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_272159____573edc2bda(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5 = False
def fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_273982_done___ini_daffb51ce5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee = False
def fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274784_done___ini_db62398fee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2 = False
def fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_405302_done___ini_8144e653b2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7 = False
def fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_405719_done___ini_f0c5f2e5f7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_405719____03f59dae02(state)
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
