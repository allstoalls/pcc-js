# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = False
def fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, local_t2p_l37_91a9f6584d_0) -> str:
    "Generated function: fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721"
    global _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l37_91a9f6584d_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_6)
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
            try:
                value_8 = local_t2p_l37_91a9f6584d_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_1ace6f09ebc9cd(value_11, False)
                local_t2p_l38_1ba6fabe56_12 = value_12
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l38_1ba6fabe56_12
                value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                value_16 = value_15 == 9
                if value_16:
                    try:
                        value_17 = local_t2p_l38_1ba6fabe56_12
                        if value_17.tag != 9:
                            raise PortableFault(1, None)
                        value_18 = value_17.cells[0].get()
                        value_19 = value_18 + "() { [native code] }"
                        value_20 = "function " + value_19
                        return value_20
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
                value_21 = local_t2p_l38_1ba6fabe56_12
                value_22 = _storage._read_tag_1ace6f09ebc9cd(value_21, _roots.operands[-1])
                value_23 = value_22 == 10
                if value_23:
                    try:
                        value_24 = local_t2p_l38_1ba6fabe56_12
                        if value_24.tag != 10:
                            raise PortableFault(1, None)
                        value_25 = value_24.cells[0].get()
                        value_26 = value_25 + "() { [native code] }"
                        value_27 = "function " + value_26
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
                value_28 = local_t2p_l38_1ba6fabe56_12
                value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                value_30 = value_29 == 12
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l38_1ba6fabe56_12
                    value_33 = _storage._read_tag_1ace6f09ebc9cd(value_32, _roots.operands[-1])
                    value_34 = value_33 == 11
                    value_31 = value_34
                value_35 = value_31
                if not value_31:
                    value_36 = local_t2p_l38_1ba6fabe56_12
                    value_37 = _storage._read_tag_1ace6f09ebc9cd(value_36, _roots.operands[-1])
                    value_38 = value_37 == 4
                    value_35 = value_38
                value_39 = value_35
                if not value_35:
                    value_40 = local_t2p_l38_1ba6fabe56_12
                    value_41 = _storage._read_tag_1ace6f09ebc9cd(value_40, _roots.operands[-1])
                    value_42 = value_41 == 5
                    value_39 = value_42
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("t2p: Promise diagnostics for source functions/errors need their original diagnostic profile")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_43)
                        _stmt_stack[-1].append(value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = local_t2p_l37_91a9f6584d_0.get()
                local_t2p_l39_f5e4bdac94_45 = _roots.bind(_Cell(value_45))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l40_8779ef86a9_46 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l41_2e65edf862_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_49 = local_t2p_l39_f5e4bdac94_45.get()
                        value_50 = value_49.tag
                        value_51 = value_50 == 7
                        value_52 = value_51
                        if value_51:
                            value_53 = local_t2p_l41_2e65edf862_47
                            value_54 = not (value_53)
                            value_52 = value_54
                        value_55 = value_52
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_55:
                        break
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l42_cf6373f4d7_55 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_57 = local_t2p_l42_cf6373f4d7_55
                                        value_58 = local_t2p_l39_f5e4bdac94_45.get()
                                        if value_58.tag != 7:
                                            raise PortableFault(1, None)
                                        value_59 = value_58._read(0)
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        value_61 = (value_60._fields[3].get() if value_60._addressed & (1 << 3) else value_60._fields[3])
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        value_63 = len(value_62.cells)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        value_65 = float(value_64)
                                        value_66 = value_57 < value_65
                                        value_67 = value_66
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_67:
                                        break
                                    try:
                                        def value_68():
                                            nonlocal local_t2p_l40_8779ef86a9_46, local_t2p_l41_2e65edf862_47, local_t2p_l42_cf6373f4d7_55
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_69 = local_t2p_l39_f5e4bdac94_45.get()
                                                    if value_69.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69._read(0)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    value_74 = local_t2p_l42_cf6373f4d7_55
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
                                                    local_t2p_l43_afdf41e8b9_77 = value_77
                                                    _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_77)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l43_afdf41e8b9_77
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_82, value_83)
                                                    if value_84:
                                                        try:
                                                            local_t2p_l41_2e65edf862_47 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_85 = local_t2p_l43_afdf41e8b9_77
                                                            if value_85 is None:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85.get()
                                                            value_87 = (value_86._fields[4].get() if value_86._addressed & (1 << 4) else value_86._fields[4])
                                                            value_88 = not (value_87)
                                                            value_89 = value_88
                                                            if value_88:
                                                                value_90 = local_t2p_l43_afdf41e8b9_77
                                                                if value_90 is None:
                                                                    raise PortableFault(1, None)
                                                                value_91 = value_90.get()
                                                                value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                                                value_93 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.get()
                                                                value_94 = _storage._equal_e18b50ad06c684(value_92, value_93)
                                                                value_89 = value_94
                                                            local_t2p_l40_8779ef86a9_46 = value_89
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                        value_68()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_95():
                                            nonlocal local_t2p_l40_8779ef86a9_46, local_t2p_l41_2e65edf862_47, local_t2p_l42_cf6373f4d7_55
                                            try:
                                                value_96 = local_t2p_l42_cf6373f4d7_55
                                                value_97 = value_96 + 1.0
                                                local_t2p_l42_cf6373f4d7_55 = value_97
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l39_f5e4bdac94_45.get()
                            _stmt_stack[-1].append(value_98)
                            if value_98.tag != 7:
                                raise PortableFault(1, None)
                            value_99 = value_98._read(0)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_100)
                            _stmt_stack[-1].append(value_101)
                            local_t2p_l39_f5e4bdac94_45.value = value_101
                        except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l40_8779ef86a9_46
                value_103 = not (value_102)
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l37_91a9f6584d_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        with _roots.heap.scope_context:
                            try:
                                value_108 = _Vector([], 0)
                                local_t2p_l44_98e87f3811_108 = _roots.bind(_Cell(value_108))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = _roots.keep(local_t2p_l44_98e87f3811_108)
                            value_111 = value_110
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_105, value_107, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_114)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_116 = local_t2p_l38_1ba6fabe56_12
                value_117 = _storage._read_tag_1ace6f09ebc9cd(value_116, _roots.operands[-1])
                value_118 = value_117 == 17
                if value_118:
                    try:
                        return "#<Map>"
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
                value_119 = local_t2p_l38_1ba6fabe56_12
                value_120 = _storage._read_tag_1ace6f09ebc9cd(value_119, _roots.operands[-1])
                value_121 = value_120 == 18
                if value_121:
                    try:
                        return "#<Set>"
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
                value_122 = local_t2p_l38_1ba6fabe56_12
                value_123 = _storage._read_tag_1ace6f09ebc9cd(value_122, _roots.operands[-1])
                value_124 = value_123 == 23
                if value_124:
                    try:
                        return "#<Promise>"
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
                value_125 = local_t2p_l38_1ba6fabe56_12
                value_126 = _storage._read_tag_1ace6f09ebc9cd(value_125, _roots.operands[-1])
                value_127 = value_126 == 0
                if value_127:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_128 = local_t2p_l37_91a9f6584d_0.get()
                            _stmt_stack[-1].append(value_128)
                            if value_128.tag != 7:
                                raise PortableFault(1, None)
                            value_129 = value_128._read(0)
                            _stmt_stack[-1].append(value_129)
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = (value_130._fields[7].get() if value_130._addressed & (1 << 7) else value_130._fields[7])
                            value_132 = value_131 != ""
                            if value_132:
                                try:
                                    value_133 = local_t2p_l37_91a9f6584d_0.get()
                                    if value_133.tag != 7:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_136 = (value_135._fields[7].get() if value_135._addressed & (1 << 7) else value_135._fields[7])
                                    value_137 = value_136 + ">"
                                    value_138 = "#<" + value_137
                                    return value_138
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
                            value_139 = local_t2p_l37_91a9f6584d_0.get()
                            _stmt_stack[-1].append(value_139)
                            if value_139.tag != 7:
                                raise PortableFault(1, None)
                            value_140 = value_139._read(0)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_141)
                            _stmt_stack[-1].append(value_142)
                            local_t2p_l45_43479e4ff3_142 = value_142
                            _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_142)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_144 = local_t2p_l45_43479e4ff3_142
                            value_145 = value_144.tag
                            value_146 = value_145 == 7
                            value_147 = value_146
                            if value_146:
                                value_148 = local_t2p_l45_43479e4ff3_142
                                if value_148.tag != 7:
                                    raise PortableFault(1, None)
                                value_149 = value_148._read(0)
                                _stmt_stack[-1].append(value_149)
                                value_150 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _reference_identity(value_149) == _reference_identity(value_150)
                                value_147 = value_151
                            if value_147:
                                try:
                                    return "#<Object>"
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
                value_152 = _Cell("t2p: Promise executor diagnostics for this object kind/prototype are not translated yet")
                _stmt_stack[-1].append(value_152)
                value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_152)
                _stmt_stack[-1].append(value_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = False
def fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3):
    "Generated function: fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9"
    global _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9, unit_73e301235121, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l154_d6377fcd0c_2.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l154_d6377fcd0c_2.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = value_12 - 1.0
                if value_5 is not None:
                    raise value_5
                value_6._cell(0).value = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l154_d6377fcd0c_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = value_16 != 0.0
                if value_17:
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_18)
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
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l155_a896252f35_3.get()
                value_20 = value_19 == 3.0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l152_3241db987f_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l153_32630c5be0_1.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _roots.keep(_Vector([value_30], 1))
                                local_t2p_l156_cfe87aebb9_31 = _roots.bind(_Cell(value_31))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l156_cfe87aebb9_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_24, value_26, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_37 = local_t2p_l152_3241db987f_0.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l153_32630c5be0_1.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _roots.keep(_Vector([value_46], 1))
                                local_t2p_l157_50fb04dc1b_47 = _roots.bind(_Cell(value_47))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l157_50fb04dc1b_47)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_40, value_42, value_51)
                        _stmt_stack[-1].append(value_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = False
def fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = True
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l221_d6c300ab65_1.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l222_6f0d581dde_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l222_6f0d581dde_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, value_4, value_11)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = True
    with state._heap.frame(state, (local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l251_ee109d0e5e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l253_976a7ba71d_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l252_8ef0626be3_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, value_5, value_7, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
