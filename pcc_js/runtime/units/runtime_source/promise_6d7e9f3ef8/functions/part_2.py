# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = False
def fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, local_t2p_l4422_c7c7618fe5_0, local_t2p_l4423_2cf44da0e2_1, local_t2p_l4424_2fdbad544e_2):
    "Generated function: fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1"
    global _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = True
    with state._heap.frame(state, (local_t2p_l4422_c7c7618fe5_0, local_t2p_l4423_2cf44da0e2_1, local_t2p_l4424_2fdbad544e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4422_c7c7618fe5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4423_2cf44da0e2_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4422_c7c7618fe5_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4424_2fdbad544e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_10, value_13, value_15)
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

_linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = False
def fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, local_t2p_l4537_0c399c9e35_0, local_t2p_l4538_60415644c0_1, local_t2p_l4539_0c4fd4752c_2):
    "Generated function: fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1"
    global _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1, unit_10a897eda7c4, unit_232313f05355, unit_276a81d31fb4, unit_3709fadcad49, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = True
    with state._heap.frame(state, (local_t2p_l4537_0c399c9e35_0, local_t2p_l4538_60415644c0_1, local_t2p_l4539_0c4fd4752c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4537_0c399c9e35_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4540_e4469d3fb5_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                local_t2p_l4541_818c96ec63_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_11 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l4537_0c399c9e35_0.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _storage._copy_722c8d56560652(value_13, False)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell("resolve")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                                _stmt_stack[-1].append(value_17)
                                local_t2p_l4542_c6e8b4e3a4_17 = _roots.bind(_Cell(value_17))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l4542_c6e8b4e3a4_17.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_21)
                                value_23 = not (value_22)
                                if value_23:
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = _Cell("Promise resolve is not callable")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l4538_60415644c0_1.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(0.0)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l4541_818c96ec63_9.value = _storage._store_722c8d56560652(local_t2p_l4541_818c96ec63_9.value, value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_32 = _Vector([], 0)
                                        local_t2p_l4543_46b994ae61_32 = _roots.bind(_Cell(value_32))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_34 = _roots.keep(local_t2p_l4543_46b994ae61_32)
                                    value_35 = value_34
                                local_t2p_l4544_dbb400120f_35 = _roots.bind(_Cell(value_35))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_37 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(1.0)
                                        local_t2p_l4545_71001a932d_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = _roots.keep(local_t2p_l4545_71001a932d_37)
                                    value_40 = value_39
                                local_t2p_l4546_84a7710207_40 = _roots.bind(_Cell(value_40))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l4541_818c96ec63_9.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _storage._copy_722c8d56560652(value_42, False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(0.0)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_44, value_45)
                                local_t2p_l4547_27a8baf139_46 = value_46
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_48 = local_t2p_l4547_27a8baf139_46
                                        value_49 = value_48 >= 0.0
                                        value_50 = value_49
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_50:
                                        break
                                    try:
                                        def value_51():
                                            nonlocal local_t2p_l4547_27a8baf139_46
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_52 = local_t2p_l4541_818c96ec63_9.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l4547_27a8baf139_46
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_54, value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    local_t2p_l4548_213da3da23_57 = value_57
                                                    _roots.scopes[-1].append(local_t2p_l4548_213da3da23_57)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_59 = local_t2p_l4544_dbb400120f_35.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = len(value_60.cells)
                                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                                    value_63 = float(value_62)
                                                    local_t2p_l4549_5b9e5e7599_63 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_65 = local_t2p_l4544_dbb400120f_35.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = value_66.capacity
                                                    try:
                                                        value_66.cells.append(_Cell(value_67))
                                                        value_69 = len(value_66.cells)
                                                        value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                                        if value_66.capacity != value_68:
                                                            value_66.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_70 = None
                                                    try:
                                                        value_72 = local_t2p_l4546_84a7710207_40.get()
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        value_71 = value_73
                                                    except PortableFault as value_74:
                                                        value_70 = value_74
                                                        value_71 = None
                                                    value_75 = local_t2p_l4546_84a7710207_40.get()
                                                    if value_75 is None:
                                                        raise PortableFault(1, None)
                                                    value_76 = value_75.get()
                                                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                    value_78 = value_77 + 1.0
                                                    if value_70 is not None:
                                                        raise value_70
                                                    value_71._cell(0).value = value_78
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l4542_c6e8b4e3a4_17.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l4537_0c399c9e35_0.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_85 = local_t2p_l4548_213da3da23_57
                                                            value_86 = _storage._copy_722c8d56560652(value_85, False)
                                                            value_87 = _Cell(value_86)
                                                            value_88 = _Vector([value_87], 1)
                                                            local_t2p_l4550_797ae360c4_88 = _roots.bind(_Cell(value_88))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_90 = _roots.keep(local_t2p_l4550_797ae360c4_88)
                                                        value_91 = value_90
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_81, value_84, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    local_t2p_l4551_617effb96f_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l4551_617effb96f_93)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_95 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(False)
                                                            local_t2p_l4552_d6094fb4fa_95 = _roots.bind(_Cell(value_95))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_97 = _roots.keep(local_t2p_l4552_d6094fb4fa_95)
                                                        value_98 = value_97
                                                    local_t2p_l4553_494f0a2641_98 = value_98
                                                    _roots.scopes[-1].append(local_t2p_l4553_494f0a2641_98)
                                                with _roots.heap.statement_context:
                                                    value_100 = local_t2p_l4539_0c4fd4752c_2.get()
                                                    value_101 = value_100 == 1.0
                                                    value_102 = value_101
                                                    if not value_101:
                                                        value_103 = local_t2p_l4539_0c4fd4752c_2.get()
                                                        value_104 = value_103 == 3.0
                                                        value_102 = value_104
                                                    if value_102:
                                                        value_106 = local_t2p_l4540_e4469d3fb5_7.get()
                                                        _stmt_stack[-1].append(value_106)
                                                        if value_106 is None:
                                                            raise PortableFault(1, None)
                                                        value_107 = value_106.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _storage._copy_722c8d56560652(value_108, False)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_105 = value_109
                                                    else:
                                                        value_110 = _Cell("")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l4539_0c4fd4752c_2.get()
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = local_t2p_l4540_e4469d3fb5_7.get()
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l4544_dbb400120f_35.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = local_t2p_l4546_84a7710207_40.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = local_t2p_l4549_5b9e5e7599_63
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l4553_494f0a2641_98
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        def value_124(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_125 = capture0.get()
                                                                value_126 = _Cell(value_125)
                                                                value_127 = capture1.get()
                                                                value_128 = _Cell(value_127)
                                                                value_129 = capture2.get()
                                                                value_130 = _Cell(value_129)
                                                                value_131 = capture3.get()
                                                                value_132 = _Cell(value_131)
                                                                value_133 = capture4.get()
                                                                value_134 = _Cell(value_133)
                                                                value_135 = capture5.get()
                                                                value_136 = _Cell(value_135)
                                                                return value_124(value_126, value_128, value_130, value_132, value_134, value_136)
                                                            return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_137 = _roots.keep(value_124(value_113, value_115, value_117, value_119, value_121, value_123))
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_110, value_111, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_105 = value_139
                                                    local_t2p_l4554_5568f06666_139 = value_105
                                                    _roots.scopes[-1].append(local_t2p_l4554_5568f06666_139)
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l4539_0c4fd4752c_2.get()
                                                    value_142 = value_141 == 0.0
                                                    value_143 = value_142
                                                    if not value_142:
                                                        value_144 = local_t2p_l4539_0c4fd4752c_2.get()
                                                        value_145 = value_144 == 1.0
                                                        value_143 = value_145
                                                    if value_143:
                                                        value_147 = local_t2p_l4540_e4469d3fb5_7.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        if value_147 is None:
                                                            raise PortableFault(1, None)
                                                        value_148 = value_147.get()
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _storage._copy_722c8d56560652(value_149, False)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_146 = value_150
                                                    else:
                                                        value_151 = _Cell("")
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l4539_0c4fd4752c_2.get()
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l4540_e4469d3fb5_7.get()
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l4544_dbb400120f_35.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l4546_84a7710207_40.get()
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = local_t2p_l4549_5b9e5e7599_63
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l4553_494f0a2641_98
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        def value_165(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_166 = capture0.get()
                                                                value_167 = _Cell(value_166)
                                                                value_168 = capture1.get()
                                                                value_169 = _Cell(value_168)
                                                                value_170 = capture2.get()
                                                                value_171 = _Cell(value_170)
                                                                value_172 = capture3.get()
                                                                value_173 = _Cell(value_172)
                                                                value_174 = capture4.get()
                                                                value_175 = _Cell(value_174)
                                                                value_176 = capture5.get()
                                                                value_177 = _Cell(value_176)
                                                                return value_165(value_167, value_169, value_171, value_173, value_175, value_177)
                                                            return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_178 = _roots.keep(value_165(value_154, value_156, value_158, value_160, value_162, value_164))
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_151, value_152, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_146 = value_180
                                                    local_t2p_l4555_dfb613ac53_180 = value_146
                                                    _roots.scopes[-1].append(local_t2p_l4555_dfb613ac53_180)
                                                with _roots.heap.statement_context:
                                                    value_182 = local_t2p_l4551_617effb96f_93
                                                    value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell("then")
                                                    _stmt_stack[-1].append(value_185)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_186 = local_t2p_l4554_5568f06666_139
                                                            value_187 = _storage._copy_722c8d56560652(value_186, False)
                                                            value_188 = _Cell(value_187)
                                                            value_189 = local_t2p_l4555_dfb613ac53_180
                                                            value_190 = _storage._copy_722c8d56560652(value_189, False)
                                                            value_191 = _Cell(value_190)
                                                            value_192 = _Vector([value_188, value_191], 2)
                                                            local_t2p_l4556_bcd08b84a6_192 = _roots.bind(_Cell(value_192))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_194 = _roots.keep(local_t2p_l4556_bcd08b84a6_192)
                                                        value_195 = value_194
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_184, value_185, value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                _stmt_stack.append([])
                                                try:
                                                    value_198 = local_t2p_l4541_818c96ec63_9.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _storage._copy_722c8d56560652(value_198, False)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l4547_27a8baf139_46
                                                    value_202 = value_201 + 1.0
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_200, value_203)
                                                    local_t2p_l4547_27a8baf139_46 = value_204
                                                except (_Return, _Thrown) as _stmt_error:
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
                                value_205 = local_t2p_l4539_0c4fd4752c_2.get()
                                value_206 = value_205 == 3.0
                                if value_206:
                                    try:
                                        value_207 = None
                                        try:
                                            value_209 = local_t2p_l4546_84a7710207_40.get()
                                            if value_209 is None:
                                                raise PortableFault(1, None)
                                            value_210 = value_209.get()
                                            value_208 = value_210
                                        except PortableFault as value_211:
                                            value_207 = value_211
                                            value_208 = None
                                        value_212 = local_t2p_l4546_84a7710207_40.get()
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212.get()
                                        value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                                        value_215 = value_214 - 1.0
                                        if value_207 is not None:
                                            raise value_207
                                        value_208._cell(0).value = value_215
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_216 = local_t2p_l4546_84a7710207_40.get()
                                        _stmt_stack[-1].append(value_216)
                                        if value_216 is None:
                                            raise PortableFault(1, None)
                                        value_217 = value_216.get()
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                                        value_219 = value_218 == 0.0
                                        if value_219:
                                            def value_220():
                                                nonlocal local_t2p_l4547_27a8baf139_46
                                                _stmt_stack.append([])
                                                try:
                                                    value_221 = local_t2p_l4544_dbb400120f_35.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_220()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                        value_226 = local_t2p_l4539_0c4fd4752c_2.get()
                                        value_227 = value_226 != 1.0
                                        if value_227:
                                            def value_228():
                                                nonlocal local_t2p_l4547_27a8baf139_46
                                                _stmt_stack.append([])
                                                try:
                                                    value_229 = local_t2p_l4540_e4469d3fb5_7.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l4544_dbb400120f_35.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l4546_84a7710207_40.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = local_t2p_l4539_0c4fd4752c_2.get()
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_230, value_232, value_234, value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_228()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4557_5b9507a0be_237 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_239 = None
                                    try:
                                        try:
                                            def value_241():
                                                _stmt_stack.append([])
                                                try:
                                                    value_242 = local_t2p_l4541_818c96ec63_9.get()
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = _storage._copy_722c8d56560652(value_242, False)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_244)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_241()
                                        except _Thrown as value_240:
                                            if value_240.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l4558_77eaa543f0_245 = _roots.bind(_Cell(value_240.value))
                                            else:
                                                raise
                                    except BaseException as value_240:
                                        value_239 = value_240
                                    if not isinstance(value_239, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_239):
                                                pass
                                        except BaseException as value_240:
                                            value_239 = value_240
                                    if value_239 is not None:
                                        raise value_239
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_247 = local_t2p_l4540_e4469d3fb5_7.get()
                                    _stmt_stack[-1].append(value_247)
                                    if value_247 is None:
                                        raise PortableFault(1, None)
                                    value_248 = value_247.get()
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = (value_248._fields[2].get() if value_248._addressed & (1 << 2) else value_248._fields[2])
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _storage._copy_722c8d56560652(value_249, False)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_254 = local_t2p_l4557_5b9507a0be_237.get()
                                            value_255 = _storage._copy_722c8d56560652(value_254, False)
                                            value_256 = _Cell(value_255)
                                            value_257 = _Vector([value_256], 1)
                                            local_t2p_l4559_501bc7d8f3_257 = _roots.bind(_Cell(value_257))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_259 = _roots.keep(local_t2p_l4559_501bc7d8f3_257)
                                        value_260 = value_259
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_251, value_253, value_261)
                                    _stmt_stack[-1].append(value_262)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            _stmt_stack.append([])
            try:
                value_263 = local_t2p_l4540_e4469d3fb5_7.get()
                _stmt_stack[-1].append(value_263)
                if value_263 is None:
                    raise PortableFault(1, None)
                value_264 = value_263.get()
                _stmt_stack[-1].append(value_264)
                value_265 = (value_264._fields[0].get() if value_264._addressed & (1 << 0) else value_264._fields[0])
                _stmt_stack[-1].append(value_265)
                value_266 = _storage._copy_722c8d56560652(value_265, False)
                _stmt_stack[-1].append(value_266)
                raise _Return(value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = False
def fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140"
    global _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, unit_10a897eda7c4, unit_4f0fc2f83cfb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4583_be6be0ec77_0 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l4583_be6be0ec77_0
                            value_3 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_3 is None:
                                raise PortableFault(1, None)
                            value_4 = value_3.get()
                            value_5 = len(value_4.cells)
                            value_6 = int(value_5) & ((1 << 64) - 1)
                            value_7 = float(value_6)
                            value_8 = value_2 < value_7
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l4583_be6be0ec77_0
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
                                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                                    local_t2p_l4584_35a431e24c_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l4584_35a431e24c_16.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                                    value_20 = value_19 == 7
                                    if value_20:
                                        def value_21():
                                            nonlocal local_t2p_l4583_be6be0ec77_0
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_22 = local_t2p_l4584_35a431e24c_16.get()
                                                    if value_22.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_23 = value_22._read(0)
                                                    if value_23 is None:
                                                        raise PortableFault(1, None)
                                                    value_24 = value_23.get()
                                                    value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                                                    value_26 = _storage._copy_bd2038ed2e069f(value_25, False)
                                                    local_t2p_l4585_bafb6f2d70_26 = value_26
                                                    _roots.scopes[-1].append(local_t2p_l4585_bafb6f2d70_26)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_28 = local_t2p_l4585_bafb6f2d70_26
                                                    value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                                                    value_30 = value_29 == 23
                                                    value_31 = value_30
                                                    if value_30:
                                                        value_32 = local_t2p_l4585_bafb6f2d70_26
                                                        if value_32.tag != 23:
                                                            raise PortableFault(1, None)
                                                        value_33 = value_32._read(0)
                                                        _stmt_stack[-1].append(value_33)
                                                        if value_33 is None:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                                                        value_36 = not (value_35)
                                                        value_31 = value_36
                                                    if value_31:
                                                        with _roots.heap.statement_context:
                                                            value_37 = local_t2p_l4585_bafb6f2d70_26
                                                            if value_37.tag != 23:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37._read(0)
                                                            _stmt_stack[-1].append(value_38)
                                                            if value_38 is None:
                                                                raise PortableFault(1, None)
                                                            value_39 = value_38.get()
                                                            _stmt_stack[-1].append(value_39)
                                                            value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                                                            _stmt_stack[-1].append(value_41)
                                                            value_42 = _Cell(value_41)
                                                            _stmt_stack[-1].append(value_42)
                                                            value_43 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, value_42)
                                                            value_44 = "t2p: unhandled Promise rejection diagnostics and process hooks are not translated yet (reason: " + value_43
                                                            value_45 = value_44 + ")"
                                                            value_46 = _Cell(value_45)
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46)
                                                            _stmt_stack[-1].append(value_47)
                                                    else:
                                                        pass
                                        value_21()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_48 = local_t2p_l4583_be6be0ec77_0
                                value_49 = value_48 + 1.0
                                local_t2p_l4583_be6be0ec77_0 = value_49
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
                with _roots.heap.scope_context:
                    try:
                        value_50 = _Vector([], 0)
                        local_t2p_l4586_95181e4f59_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l4586_95181e4f59_50)
                    value_53 = value_52
                state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.value = value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = False
def fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state)
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a(state, local_t2p_l4609_b3f8ebca38_0, local_t2p_l4610_3d3381b811_1, local_t2p_l4611_036d9dce60_2, local_t2p_l4612_d9919790f0_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a, unit_51fda80c043a, unit_b5e5486ca7f1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = True
    with state._heap.frame(state, (local_t2p_l4609_b3f8ebca38_0, local_t2p_l4610_3d3381b811_1, local_t2p_l4611_036d9dce60_2, local_t2p_l4612_d9919790f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4610_3d3381b811_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7:
                    try:
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_8)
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
                value_9 = None
                try:
                    value_11 = local_t2p_l4610_3d3381b811_1.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4609_b3f8ebca38_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4612_d9919790f0_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_23)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c(state, local_t2p_l4613_84994d9651_0, local_t2p_l4614_7c32e4cda6_1, local_t2p_l4615_6a4951bd6d_2, local_t2p_l4616_e4a51e279d_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c, unit_276a81d31fb4, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = True
    with state._heap.frame(state, (local_t2p_l4613_84994d9651_0, local_t2p_l4614_7c32e4cda6_1, local_t2p_l4615_6a4951bd6d_2, local_t2p_l4616_e4a51e279d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4614_7c32e4cda6_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7:
                    try:
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_8)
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
                value_9 = None
                try:
                    value_11 = local_t2p_l4614_7c32e4cda6_1.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4613_84994d9651_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4616_e4a51e279d_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_16, value_21, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_24)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3(state, local_t2p_l4642_8d8858958d_0, local_t2p_l4643_cb16f7ebaa_1, local_t2p_l4644_5ce7f90671_2, local_t2p_l4645_26cd22a7a8_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3, unit_232313f05355, unit_51fda80c043a, unit_83e9fd0f714b, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = True
    with state._heap.frame(state, (local_t2p_l4642_8d8858958d_0, local_t2p_l4643_cb16f7ebaa_1, local_t2p_l4644_5ce7f90671_2, local_t2p_l4645_26cd22a7a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4645_26cd22a7a8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4646_c80d3e2077_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4646_c80d3e2077_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4643_cb16f7ebaa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l4647_92fab71588_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l4647_92fab71588_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_14, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l4648_b269f929c4_20 = value_20
                _roots.scopes[-1].append(local_t2p_l4648_b269f929c4_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4642_8d8858958d_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l4648_b269f929c4_20
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l4649_12de05ef77_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l4649_12de05ef77_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_24, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l4650_4f936ae895_33 = value_33
                _roots.scopes[-1].append(local_t2p_l4650_4f936ae895_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = _Cell("")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4646_c80d3e2077_8
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1, argument2):
                        return unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
                        value_43 = _Cell(value_42)
                        return value_40(value_43)
                    return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943), (state, capture0,))
                value_44 = _roots.keep(value_40(value_39))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_35, value_36, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l4651_7d712b55d5_46 = value_46
                _roots.scopes[-1].append(local_t2p_l4651_7d712b55d5_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l4650_4f936ae895_33
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("then")
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = local_t2p_l4651_7d712b55d5_46
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        value_54 = _Cell(value_53)
                        value_55 = _Vector([value_54], 1)
                        local_t2p_l4652_5e8421dc63_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l4652_5e8421dc63_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_50, value_51, value_59)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_f15091288e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150(state)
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
