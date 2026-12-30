# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b = False
def fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b"
    global _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b, unit_4d89f1d7a209, unit_51fda80c043a, unit_aa270f37c9f7, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l38_1ba6fabe56_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_aa270f37c9f7.fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l39_f5e4bdac94_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l39_f5e4bdac94_5.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 == 0.0
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: missing native property inventory")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                value_15 = local_t2p_l37_91a9f6584d_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                local_t2p_l40_8779ef86a9_17 = _roots.bind(_Cell(value_17))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l41_2e65edf862_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l41_2e65edf862_19)
                    value_22 = value_21
                local_t2p_l42_cf6373f4d7_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l43_afdf41e8b9_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l43_afdf41e8b9_23
                            value_26 = local_t2p_l39_f5e4bdac94_5.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = local_t2p_l39_f5e4bdac94_5.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = local_t2p_l43_afdf41e8b9_23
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
                                    local_t2p_l44_98e87f3811_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l44_98e87f3811_38.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                    if value_42:
                                        value_44 = local_t2p_l44_98e87f3811_38.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_43 = value_48
                                    else:
                                        value_49 = local_t2p_l44_98e87f3811_38.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                        value_52 = value_51
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        state._heap.poll()
                                        value_43 = value_53
                                    local_t2p_l45_43479e4ff3_53 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_55 = -(1.0)
                                    local_t2p_l46_1d7e83e9bb_55 = value_55
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l47_e24738c294_56 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_58 = local_t2p_l47_e24738c294_56
                                                value_59 = local_t2p_l40_8779ef86a9_17.get()
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                value_61 = len(value_60.cells)
                                                value_62 = int(value_61) & ((1 << 64) - 1)
                                                value_63 = float(value_62)
                                                value_64 = value_58 < value_63
                                                value_65 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_65:
                                                break
                                            try:
                                                def value_66():
                                                    nonlocal local_t2p_l43_afdf41e8b9_23, local_t2p_l46_1d7e83e9bb_55, local_t2p_l47_e24738c294_56
                                                    with _roots.heap.statement_context:
                                                        value_67 = local_t2p_l40_8779ef86a9_17.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l47_e24738c294_56
                                                        value_70 = value_69
                                                        if math.isnan(value_70):
                                                            value_70 = 0
                                                        elif math.isinf(value_70):
                                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                                        else:
                                                            value_70 = int(value_70)
                                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                                            raise PortableFault(1, None)
                                                        value_72 = value_68.cells[value_71].get()
                                                        _stmt_stack[-1].append(value_72)
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = local_t2p_l45_43479e4ff3_53.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_75, value_77)
                                                        if value_78:
                                                            try:
                                                                value_79 = local_t2p_l47_e24738c294_56
                                                                local_t2p_l46_1d7e83e9bb_55 = value_79
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                                value_66()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_80():
                                                    nonlocal local_t2p_l43_afdf41e8b9_23, local_t2p_l46_1d7e83e9bb_55, local_t2p_l47_e24738c294_56
                                                    try:
                                                        value_81 = local_t2p_l47_e24738c294_56
                                                        value_82 = value_81 + 1.0
                                                        local_t2p_l47_e24738c294_56 = value_82
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_80()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_83 = local_t2p_l46_1d7e83e9bb_55
                                    value_84 = value_83 >= 0.0
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l43_afdf41e8b9_23, local_t2p_l46_1d7e83e9bb_55
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_86 = local_t2p_l40_8779ef86a9_17.get()
                                                    if value_86 is None:
                                                        raise PortableFault(1, None)
                                                    value_87 = value_86.get()
                                                    value_88 = local_t2p_l46_1d7e83e9bb_55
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
                                                    local_t2p_l48_6e13c3f6c3_91 = value_91
                                                    _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_91)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_93 = local_t2p_l48_6e13c3f6c3_91
                                                    if value_93 is None:
                                                        raise PortableFault(1, None)
                                                    value_94 = value_93.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
                                                    value_96 = local_t2p_l44_98e87f3811_38.get()
                                                    _stmt_stack[-1].append(value_96)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = (value_97._fields[5].get() if value_97._addressed & (1 << 5) else value_97._fields[5])
                                                    value_99 = value_95 != value_98
                                                    if value_99:
                                                        with _roots.heap.statement_context:
                                                            value_100 = _Cell("t2p: native property kind differs from its implementation")
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_102 = local_t2p_l48_6e13c3f6c3_91
                                                    if value_102 is None:
                                                        raise PortableFault(1, None)
                                                    value_103 = value_102.get()
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = local_t2p_l44_98e87f3811_38.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    if value_106 is None:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = (value_107._fields[8].get() if value_107._addressed & (1 << 8) else value_107._fields[8])
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l44_98e87f3811_38.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    if value_110 is None:
                                                        raise PortableFault(1, None)
                                                    value_111 = value_110.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = (value_111._fields[9].get() if value_111._addressed & (1 << 9) else value_111._fields[9])
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f(state, value_105, value_109, value_113)
                                                with _roots.heap.statement_context:
                                                    value_115 = local_t2p_l42_cf6373f4d7_22.get()
                                                    _stmt_stack[-1].append(value_115)
                                                    if value_115 is None:
                                                        raise PortableFault(1, None)
                                                    value_116 = value_115.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_117 = local_t2p_l45_43479e4ff3_53.get()
                                                            value_118 = local_t2p_l48_6e13c3f6c3_91
                                                            if value_118 is None:
                                                                raise PortableFault(1, None)
                                                            value_119 = value_118.get()
                                                            value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                                                            value_121 = local_t2p_l48_6e13c3f6c3_91
                                                            if value_121 is None:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121.get()
                                                            value_123 = (value_122._fields[2].get() if value_122._addressed & (1 << 2) else value_122._fields[2])
                                                            value_124 = local_t2p_l48_6e13c3f6c3_91
                                                            if value_124 is None:
                                                                raise PortableFault(1, None)
                                                            value_125 = value_124.get()
                                                            value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                                                            value_127 = local_t2p_l48_6e13c3f6c3_91
                                                            if value_127 is None:
                                                                raise PortableFault(1, None)
                                                            value_128 = value_127.get()
                                                            value_129 = (value_128._fields[4].get() if value_128._addressed & (1 << 4) else value_128._fields[4])
                                                            value_130 = local_t2p_l44_98e87f3811_38.get()
                                                            if value_130 is None:
                                                                raise PortableFault(1, None)
                                                            value_131 = value_130.get()
                                                            value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                                                            value_133 = local_t2p_l44_98e87f3811_38.get()
                                                            if value_133 is None:
                                                                raise PortableFault(1, None)
                                                            value_134 = value_133.get()
                                                            value_135 = (value_134._fields[4].get() if value_134._addressed & (1 << 4) else value_134._fields[4])
                                                            value_136 = local_t2p_l44_98e87f3811_38.get()
                                                            if value_136 is None:
                                                                raise PortableFault(1, None)
                                                            value_137 = value_136.get()
                                                            value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                                                            value_139 = local_t2p_l48_6e13c3f6c3_91
                                                            if value_139 is None:
                                                                raise PortableFault(1, None)
                                                            value_140 = value_139.get()
                                                            value_141 = (value_140._fields[8].get() if value_140._addressed & (1 << 8) else value_140._fields[8])
                                                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_117, value_120, value_123, value_126, value_129, value_132, value_135, value_138, value_141)
                                                            local_t2p_l49_dfa465f779_142 = _roots.bind(_Cell(value_142))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_144 = _roots.keep(local_t2p_l49_dfa465f779_142)
                                                        value_145 = value_144
                                                    value_146 = value_116.capacity
                                                    try:
                                                        value_116.cells.append(_Cell(value_145))
                                                        value_147 = len(value_116.cells)
                                                        value_116.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
                                                        if value_116.capacity != value_146:
                                                            value_116.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                        value_85()
                                    else:
                                        def value_148():
                                            nonlocal local_t2p_l43_afdf41e8b9_23, local_t2p_l46_1d7e83e9bb_55
                                            with _roots.heap.statement_context:
                                                value_149 = local_t2p_l42_cf6373f4d7_22.get()
                                                _stmt_stack[-1].append(value_149)
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _stmt_stack[-1].append(value_150)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l45_43479e4ff3_53.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_152)
                                                        if value_152 is None:
                                                            raise PortableFault(1, None)
                                                        value_153 = value_152.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = (value_153._fields[7].get() if value_153._addressed & (1 << 7) else value_153._fields[7])
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_155)
                                                        state._heap.poll()
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_156)
                                                        state._heap.poll()
                                                        value_157 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        if value_157 is None:
                                                            raise PortableFault(1, None)
                                                        value_158 = value_157.get()
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = (value_158._fields[5].get() if value_158._addressed & (1 << 5) else value_158._fields[5])
                                                        value_160 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        if value_160 is None:
                                                            raise PortableFault(1, None)
                                                        value_161 = value_160.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = (value_161._fields[2].get() if value_161._addressed & (1 << 2) else value_161._fields[2])
                                                        value_163 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_163)
                                                        if value_163 is None:
                                                            raise PortableFault(1, None)
                                                        value_164 = value_163.get()
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = (value_164._fields[4].get() if value_164._addressed & (1 << 4) else value_164._fields[4])
                                                        value_166 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_166)
                                                        if value_166 is None:
                                                            raise PortableFault(1, None)
                                                        value_167 = value_166.get()
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = (value_167._fields[3].get() if value_167._addressed & (1 << 3) else value_167._fields[3])
                                                        value_169 = local_t2p_l44_98e87f3811_38.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        if value_169 is None:
                                                            raise PortableFault(1, None)
                                                        value_170 = value_169.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = (value_170._fields[6].get() if value_170._addressed & (1 << 6) else value_170._fields[6])
                                                        if value_171:
                                                            value_172 = ""
                                                        else:
                                                            value_173 = local_t2p_l38_1ba6fabe56_1.get()
                                                            value_174 = value_173 + "."
                                                            value_175 = local_t2p_l44_98e87f3811_38.get()
                                                            _stmt_stack[-1].append(value_175)
                                                            if value_175 is None:
                                                                raise PortableFault(1, None)
                                                            value_176 = value_175.get()
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = (value_176._fields[0].get() if value_176._addressed & (1 << 0) else value_176._fields[0])
                                                            value_178 = value_174 + value_177
                                                            value_172 = value_178
                                                        value_179 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_151, value_154, value_155, value_156, value_159, value_162, value_165, value_168, value_172))
                                                        local_t2p_l50_a93244f920_179 = _roots.bind(_Cell(value_179))
                                                    value_181 = _roots.keep(local_t2p_l50_a93244f920_179)
                                                    value_182 = value_181
                                                value_183 = value_150.capacity
                                                try:
                                                    value_150.cells.append(_Cell(value_182))
                                                    value_184 = len(value_150.cells)
                                                    value_150.capacity = value_183 if value_184 <= value_183 else max(value_184, max(1, value_183 * 2))
                                                    if value_150.capacity != value_183:
                                                        value_150.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_148()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_185 = local_t2p_l43_afdf41e8b9_23
                                value_186 = value_185 + 1.0
                                local_t2p_l43_afdf41e8b9_23 = value_186
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l51_495981ac44_186 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_188 = local_t2p_l51_495981ac44_186
                            value_189 = local_t2p_l40_8779ef86a9_17.get()
                            if value_189 is None:
                                raise PortableFault(1, None)
                            value_190 = value_189.get()
                            value_191 = len(value_190.cells)
                            value_192 = int(value_191) & ((1 << 64) - 1)
                            value_193 = float(value_192)
                            value_194 = value_188 < value_193
                            value_195 = value_194
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_195:
                            break
                        try:
                            try:
                                local_t2p_l52_4223434bf1_195 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l53_5fc9cb59f5_196 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_198 = local_t2p_l53_5fc9cb59f5_196
                                            value_199 = local_t2p_l39_f5e4bdac94_5.get()
                                            if value_199 is None:
                                                raise PortableFault(1, None)
                                            value_200 = value_199.get()
                                            value_201 = len(value_200.cells)
                                            value_202 = int(value_201) & ((1 << 64) - 1)
                                            value_203 = float(value_202)
                                            value_204 = value_198 < value_203
                                            value_205 = value_204
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_205:
                                            break
                                        try:
                                            def value_206():
                                                nonlocal local_t2p_l51_495981ac44_186, local_t2p_l52_4223434bf1_195, local_t2p_l53_5fc9cb59f5_196
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_207 = local_t2p_l39_f5e4bdac94_5.get()
                                                        if value_207 is None:
                                                            raise PortableFault(1, None)
                                                        value_208 = value_207.get()
                                                        value_209 = local_t2p_l53_5fc9cb59f5_196
                                                        value_210 = value_209
                                                        if math.isnan(value_210):
                                                            value_210 = 0
                                                        elif math.isinf(value_210):
                                                            value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                                                        else:
                                                            value_210 = int(value_210)
                                                        value_211 = int(value_210) & ((1 << 64) - 1)
                                                        if value_211 < 0 or value_211 >= len(value_208.cells):
                                                            raise PortableFault(1, None)
                                                        value_212 = value_208.cells[value_211].get()
                                                        local_t2p_l54_0591951947_212 = value_212
                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_212)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_214 = local_t2p_l54_0591951947_212
                                                        if value_214 is None:
                                                            raise PortableFault(1, None)
                                                        value_215 = value_214.get()
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
                                                        if value_216:
                                                            value_218 = local_t2p_l54_0591951947_212
                                                            if value_218 is None:
                                                                raise PortableFault(1, None)
                                                            value_219 = value_218.get()
                                                            _stmt_stack[-1].append(value_219)
                                                            value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_217 = value_222
                                                        else:
                                                            value_223 = local_t2p_l54_0591951947_212
                                                            if value_223 is None:
                                                                raise PortableFault(1, None)
                                                            value_224 = value_223.get()
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = (value_224._fields[0].get() if value_224._addressed & (1 << 0) else value_224._fields[0])
                                                            value_226 = value_225
                                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                                            _stmt_stack[-1].append(value_227)
                                                            state._heap.poll()
                                                            value_217 = value_227
                                                        local_t2p_l55_88de113ff7_227 = value_217
                                                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_227)
                                                    with _roots.heap.statement_context:
                                                        value_229 = local_t2p_l40_8779ef86a9_17.get()
                                                        _stmt_stack[-1].append(value_229)
                                                        if value_229 is None:
                                                            raise PortableFault(1, None)
                                                        value_230 = value_229.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = local_t2p_l51_495981ac44_186
                                                        value_232 = value_231
                                                        if math.isnan(value_232):
                                                            value_232 = 0
                                                        elif math.isinf(value_232):
                                                            value_232 = ((1 << 64) - 1) if value_232 > 0 else 0
                                                        else:
                                                            value_232 = int(value_232)
                                                        value_233 = int(value_232) & ((1 << 64) - 1)
                                                        if value_233 < 0 or value_233 >= len(value_230.cells):
                                                            raise PortableFault(1, None)
                                                        value_234 = value_230.cells[value_233].get()
                                                        _stmt_stack[-1].append(value_234)
                                                        if value_234 is None:
                                                            raise PortableFault(1, None)
                                                        value_235 = value_234.get()
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = (value_235._fields[0].get() if value_235._addressed & (1 << 0) else value_235._fields[0])
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = local_t2p_l55_88de113ff7_227
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_237, value_239)
                                                        if value_240:
                                                            try:
                                                                local_t2p_l52_4223434bf1_195 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                            value_206()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_241():
                                                nonlocal local_t2p_l51_495981ac44_186, local_t2p_l52_4223434bf1_195, local_t2p_l53_5fc9cb59f5_196
                                                try:
                                                    value_242 = local_t2p_l53_5fc9cb59f5_196
                                                    value_243 = value_242 + 1.0
                                                    local_t2p_l53_5fc9cb59f5_196 = value_243
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_241()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_244 = local_t2p_l52_4223434bf1_195
                                value_245 = not (value_244)
                                if value_245:
                                    _stmt_stack.append([])
                                    try:
                                        value_246 = local_t2p_l42_cf6373f4d7_22.get()
                                        _stmt_stack[-1].append(value_246)
                                        if value_246 is None:
                                            raise PortableFault(1, None)
                                        value_247 = value_246.get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = local_t2p_l40_8779ef86a9_17.get()
                                        _stmt_stack[-1].append(value_248)
                                        if value_248 is None:
                                            raise PortableFault(1, None)
                                        value_249 = value_248.get()
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = local_t2p_l51_495981ac44_186
                                        value_251 = value_250
                                        if math.isnan(value_251):
                                            value_251 = 0
                                        elif math.isinf(value_251):
                                            value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                                        else:
                                            value_251 = int(value_251)
                                        value_252 = int(value_251) & ((1 << 64) - 1)
                                        if value_252 < 0 or value_252 >= len(value_249.cells):
                                            raise PortableFault(1, None)
                                        value_253 = value_249.cells[value_252].get()
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = value_247.capacity
                                        try:
                                            value_247.cells.append(_Cell(value_253))
                                            value_255 = len(value_247.cells)
                                            value_247.capacity = value_254 if value_255 <= value_254 else max(value_255, max(1, value_254 * 2))
                                            if value_247.capacity != value_254:
                                                value_247.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_256 = local_t2p_l51_495981ac44_186
                                value_257 = value_256 + 1.0
                                local_t2p_l51_495981ac44_186 = value_257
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
                value_258 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = local_t2p_l42_cf6373f4d7_22.get()
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_259, value_261)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_newObject_16655____6694462ba1 = False
def fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1):
    "Generated function: fn_t2p_rt_core_ts_newObject_16655____6694462ba1"
    global _linked_fn_t2p_rt_core_ts_newObject_16655____6694462ba1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newObject_16655____6694462ba1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newObject_16655____6694462ba1 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l70_df915044d4_0.get()
                        _stmt_stack[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l72_8a8b358134_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l72_8a8b358134_4)
                            value_7 = value_6
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9._empty_0
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l71_410ee583b3_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l73_0c46b7f83c_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l73_0c46b7f83c_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l74_dfd2936577_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l74_dfd2936577_16)
                            value_19 = value_18
                        value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_3, "", "", value_7, value_8, value_10, value_11, "", True, False, "", value_15, value_19))
                        local_t2p_l75_8904cfc5f1_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l75_8904cfc5f1_20)
                    value_23 = value_22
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

_linked_fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba = False
def fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba"
    global _linked_fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l154_d6377fcd0c_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                local_t2p_l156_cfe87aebb9_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l154_d6377fcd0c_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                local_t2p_l157_50fb04dc1b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l157_50fb04dc1b_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l158_d72a5b5a82_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l156_cfe87aebb9_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17.tag
                value_19 = value_18 == 0
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l158_d72a5b5a82_15
                    value_22 = local_t2p_l156_cfe87aebb9_5.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22.tag != 1:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = value_27 * 2.0
                    value_29 = value_21 > value_28
                    value_20 = value_29
                if value_20:
                    with _roots.heap.scope_context:
                        try:
                            local_t2p_l159_6525af1b89_29 = 16.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_31 = local_t2p_l159_6525af1b89_29
                                    value_32 = local_t2p_l158_d72a5b5a82_15
                                    value_33 = value_31 < value_32
                                    value_34 = value_33
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_34:
                                    break
                                try:
                                    try:
                                        value_35 = local_t2p_l159_6525af1b89_29
                                        value_36 = value_35 * 2.0
                                        local_t2p_l159_6525af1b89_29 = value_36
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
                                    value_37 = _Vector([], 0)
                                    local_t2p_l160_dba3228c45_37 = _roots.bind(_Cell(value_37))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = _roots.keep(local_t2p_l160_dba3228c45_37)
                                value_40 = value_39
                            local_t2p_l161_56399994a4_40 = _roots.bind(_Cell(value_40))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l162_8080691cd2_41 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_43 = local_t2p_l162_8080691cd2_41
                                        value_44 = local_t2p_l159_6525af1b89_29
                                        value_45 = value_43 < value_44
                                        value_46 = value_45
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_46:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l158_d72a5b5a82_15, local_t2p_l159_6525af1b89_29, local_t2p_l162_8080691cd2_41
                                            with _roots.heap.statement_context:
                                                value_48 = local_t2p_l161_56399994a4_40.get()
                                                _stmt_stack[-1].append(value_48)
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = -(1.0)
                                                value_51 = value_49.capacity
                                                try:
                                                    value_49.cells.append(_Cell(value_50))
                                                    value_52 = len(value_49.cells)
                                                    value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                                    if value_49.capacity != value_51:
                                                        value_49.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_47()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_53():
                                            nonlocal local_t2p_l158_d72a5b5a82_15, local_t2p_l159_6525af1b89_29, local_t2p_l162_8080691cd2_41
                                            try:
                                                value_54 = local_t2p_l162_8080691cd2_41
                                                value_55 = value_54 + 1.0
                                                local_t2p_l162_8080691cd2_41 = value_55
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_53()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l161_56399994a4_40.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = _Vector([], 0)
                                    local_t2p_l163_2b47db7f96_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l163_2b47db7f96_58)
                                value_61 = value_60
                            value_62 = value_61
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4549____53cb4a73b9(1, (value_57, value_62,))
                            _stmt_stack[-1].append(value_63)
                            local_t2p_l156_cfe87aebb9_5.value = value_63
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_64 = None
                            try:
                                value_66 = local_t2p_l154_d6377fcd0c_0.get()
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                value_65 = value_67
                            except PortableFault as value_68:
                                value_64 = value_68
                                value_65 = None
                            value_69 = local_t2p_l156_cfe87aebb9_5.get()
                            if value_64 is not None:
                                raise value_64
                            value_65._cell(4).value = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_70 = local_t2p_l156_cfe87aebb9_5.get()
                if value_70.tag != 1:
                    raise PortableFault(1, None)
                value_71 = value_70._read(0)
                local_t2p_l164_eedf7b2887_71 = value_71
                _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_71)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_73 = local_t2p_l156_cfe87aebb9_5.get()
                if value_73.tag != 1:
                    raise PortableFault(1, None)
                value_74 = value_73._read(1)
                local_t2p_l165_e9f40e69ab_74 = value_74
                _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_74)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_76 = local_t2p_l164_eedf7b2887_71
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                value_78 = len(value_77.cells)
                value_79 = int(value_78) & ((1 << 64) - 1)
                value_80 = float(value_79)
                local_t2p_l166_17780fbaaa_80 = value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_82 = local_t2p_l165_e9f40e69ab_74
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    value_84 = len(value_83.cells)
                    value_85 = int(value_84) & ((1 << 64) - 1)
                    value_86 = float(value_85)
                    local_t2p_l167_539316a31d_86 = value_86
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_88 = local_t2p_l167_539316a31d_86
                            value_89 = local_t2p_l158_d72a5b5a82_15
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
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l157_50fb04dc1b_9
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l167_539316a31d_86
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
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l166_17780fbaaa_80
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_propertyHash_25038____ebe85aadea(state, value_100, value_102)
                                value_104 = local_t2p_l166_17780fbaaa_80
                                if value_104 == 0.0:
                                    value_105 = float('nan')
                                else:
                                    try:
                                        value_105 = math.fmod(value_103, value_104)
                                    except ValueError:
                                        value_105 = float('nan')
                                local_t2p_l168_b0cb593167_105 = value_105
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_107 = local_t2p_l164_eedf7b2887_71
                                if value_107 is None:
                                    raise PortableFault(1, None)
                                value_108 = value_107.get()
                                value_109 = local_t2p_l168_b0cb593167_105
                                value_110 = value_109
                                if math.isnan(value_110):
                                    value_110 = 0
                                elif math.isinf(value_110):
                                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                else:
                                    value_110 = int(value_110)
                                value_111 = int(value_110) & ((1 << 64) - 1)
                                if value_111 < 0 or value_111 >= len(value_108.cells):
                                    raise PortableFault(1, None)
                                value_112 = value_108.cells[value_111].get()
                                local_t2p_l169_cfb1510321_112 = value_112
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l169_cfb1510321_112
                                value_115 = value_114 < 0.0
                                if value_115:
                                    with _roots.heap.statement_context:
                                        value_116 = local_t2p_l165_e9f40e69ab_74
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l167_539316a31d_86
                                        value_119 = value_117.capacity
                                        try:
                                            value_117.cells.append(_Cell(value_118))
                                            value_120 = len(value_117.cells)
                                            value_117.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                                            if value_117.capacity != value_119:
                                                value_117.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    with _roots.heap.statement_context:
                                        value_121 = local_t2p_l165_e9f40e69ab_74
                                        if value_121 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_121.get()
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l165_e9f40e69ab_74
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l169_cfb1510321_112
                                        value_126 = value_125
                                        if math.isnan(value_126):
                                            value_126 = 0
                                        elif math.isinf(value_126):
                                            value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                        else:
                                            value_126 = int(value_126)
                                        value_127 = int(value_126) & ((1 << 64) - 1)
                                        if value_127 < 0 or value_127 >= len(value_124.cells):
                                            raise PortableFault(1, None)
                                        value_128 = value_124.cells[value_127].get()
                                        value_129 = value_122.capacity
                                        try:
                                            value_122.cells.append(_Cell(value_128))
                                            value_130 = len(value_122.cells)
                                            value_122.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                                            if value_122.capacity != value_129:
                                                value_122.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_131 = None
                                        try:
                                            value_133 = local_t2p_l165_e9f40e69ab_74
                                            if value_133 is None:
                                                raise PortableFault(1, None)
                                            value_134 = value_133.get()
                                            value_132 = value_134
                                        except PortableFault as value_135:
                                            value_131 = value_135
                                            value_132 = None
                                        value_136 = local_t2p_l169_cfb1510321_112
                                        value_137 = value_136
                                        if math.isnan(value_137):
                                            value_137 = 0
                                        elif math.isinf(value_137):
                                            value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                        else:
                                            value_137 = int(value_137)
                                        value_138 = int(value_137) & ((1 << 64) - 1)
                                        value_139 = local_t2p_l167_539316a31d_86
                                        if value_131 is not None:
                                            raise value_131
                                        if value_138 < 0 or value_138 >= len(value_132.cells):
                                            raise PortableFault(1, None)
                                        value_132.cells[value_138].value = value_139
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
                                value_140 = None
                                try:
                                    value_142 = local_t2p_l164_eedf7b2887_71
                                    if value_142 is None:
                                        raise PortableFault(1, None)
                                    value_143 = value_142.get()
                                    value_141 = value_143
                                except PortableFault as value_144:
                                    value_140 = value_144
                                    value_141 = None
                                value_145 = local_t2p_l168_b0cb593167_105
                                value_146 = value_145
                                if math.isnan(value_146):
                                    value_146 = 0
                                elif math.isinf(value_146):
                                    value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                else:
                                    value_146 = int(value_146)
                                value_147 = int(value_146) & ((1 << 64) - 1)
                                value_148 = local_t2p_l167_539316a31d_86
                                if value_140 is not None:
                                    raise value_140
                                if value_147 < 0 or value_147 >= len(value_141.cells):
                                    raise PortableFault(1, None)
                                value_141.cells[value_147].value = value_148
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
                                value_149 = local_t2p_l167_539316a31d_86
                                value_150 = value_149 + 1.0
                                local_t2p_l167_539316a31d_86 = value_150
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
                value_151 = local_t2p_l164_eedf7b2887_71
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l155_a896252f35_1.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l166_17780fbaaa_80
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_propertyHash_25038____ebe85aadea(state, value_154, value_156)
                value_158 = local_t2p_l166_17780fbaaa_80
                if value_158 == 0.0:
                    value_159 = float('nan')
                else:
                    try:
                        value_159 = math.fmod(value_157, value_158)
                    except ValueError:
                        value_159 = float('nan')
                value_160 = value_159
                if math.isnan(value_160):
                    value_160 = 0
                elif math.isinf(value_160):
                    value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                else:
                    value_160 = int(value_160)
                value_161 = int(value_160) & ((1 << 64) - 1)
                if value_161 < 0 or value_161 >= len(value_152.cells):
                    raise PortableFault(1, None)
                value_162 = value_152.cells[value_161].get()
                local_t2p_l170_ee05324780_162 = value_162
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l170_ee05324780_162
                value_165 = value_164 < 0.0
                if value_165:
                    try:
                        value_166 = -(1.0)
                        return value_166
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
                value_167 = local_t2p_l165_e9f40e69ab_74
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167.get()
                value_169 = local_t2p_l170_ee05324780_162
                value_170 = value_169
                if math.isnan(value_170):
                    value_170 = 0
                elif math.isinf(value_170):
                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                else:
                    value_170 = int(value_170)
                value_171 = int(value_170) & ((1 << 64) - 1)
                if value_171 < 0 or value_171 >= len(value_168.cells):
                    raise PortableFault(1, None)
                value_172 = value_168.cells[value_171].get()
                local_t2p_l171_a234491217_172 = value_172
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_174 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_174:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_175 = local_t2p_l157_50fb04dc1b_9
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    value_177 = local_t2p_l171_a234491217_172
                                    value_178 = value_177
                                    if math.isnan(value_178):
                                        value_178 = 0
                                    elif math.isinf(value_178):
                                        value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                    else:
                                        value_178 = int(value_178)
                                    value_179 = int(value_178) & ((1 << 64) - 1)
                                    if value_179 < 0 or value_179 >= len(value_176.cells):
                                        raise PortableFault(1, None)
                                    value_180 = value_176.cells[value_179].get()
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                                    local_t2p_l172_329f1406cf_182 = value_182
                                    _roots.scopes[-1].append(local_t2p_l172_329f1406cf_182)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_184 = local_t2p_l155_a896252f35_1.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = value_184.tag
                                    value_186 = value_185 == 4
                                    value_187 = value_186
                                    if value_186:
                                        value_188 = local_t2p_l172_329f1406cf_182
                                        value_189 = value_188.tag
                                        value_190 = value_189 == 4
                                        value_187 = value_190
                                    value_191 = value_187
                                    if value_187:
                                        value_192 = local_t2p_l172_329f1406cf_182
                                        if value_192.tag != 4:
                                            raise PortableFault(1, None)
                                        value_193 = value_192._read(0)
                                        value_194 = local_t2p_l155_a896252f35_1.get()
                                        _stmt_stack[-1].append(value_194)
                                        if value_194.tag != 4:
                                            raise PortableFault(1, None)
                                        value_195 = value_194._read(0)
                                        value_196 = value_193 == value_195
                                        value_191 = value_196
                                    if value_191:
                                        def value_197():
                                            nonlocal local_t2p_l158_d72a5b5a82_15, local_t2p_l166_17780fbaaa_80, local_t2p_l170_ee05324780_162, local_t2p_l171_a234491217_172
                                            with _roots.heap.statement_context:
                                                value_198 = local_t2p_l171_a234491217_172
                                                return (value_198,)
                                        _forwarded = value_197()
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
                                    value_199 = local_t2p_l155_a896252f35_1.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = value_199.tag
                                    value_201 = value_200 == 6
                                    value_202 = value_201
                                    if value_201:
                                        value_203 = local_t2p_l172_329f1406cf_182
                                        value_204 = value_203.tag
                                        value_205 = value_204 == 6
                                        value_202 = value_205
                                    value_206 = value_202
                                    if value_202:
                                        value_207 = local_t2p_l172_329f1406cf_182
                                        if value_207.tag != 6:
                                            raise PortableFault(1, None)
                                        value_208 = value_207._read(0)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = local_t2p_l155_a896252f35_1.get()
                                        _stmt_stack[-1].append(value_209)
                                        if value_209.tag != 6:
                                            raise PortableFault(1, None)
                                        value_210 = value_209._read(0)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _reference_identity(value_208) == _reference_identity(value_210)
                                        value_206 = value_211
                                    if value_206:
                                        def value_212():
                                            nonlocal local_t2p_l158_d72a5b5a82_15, local_t2p_l166_17780fbaaa_80, local_t2p_l170_ee05324780_162, local_t2p_l171_a234491217_172
                                            with _roots.heap.statement_context:
                                                value_213 = local_t2p_l171_a234491217_172
                                                return (value_213,)
                                        _forwarded = value_212()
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
                                    value_214 = local_t2p_l171_a234491217_172
                                    value_215 = local_t2p_l170_ee05324780_162
                                    value_216 = value_214 == value_215
                                    if value_216:
                                        def value_217():
                                            nonlocal local_t2p_l158_d72a5b5a82_15, local_t2p_l166_17780fbaaa_80, local_t2p_l170_ee05324780_162, local_t2p_l171_a234491217_172
                                            with _roots.heap.statement_context:
                                                value_218 = -(1.0)
                                                return (value_218,)
                                        _forwarded = value_217()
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
                                    value_219 = local_t2p_l165_e9f40e69ab_74
                                    if value_219 is None:
                                        raise PortableFault(1, None)
                                    value_220 = value_219.get()
                                    value_221 = local_t2p_l171_a234491217_172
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
                                    local_t2p_l171_a234491217_172 = value_224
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_argumentAlias_30280____2c267c29cc(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_argumentAlias_30280____2c267c29cc"
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l198_da5bf2b888_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_1ace6f09ebc9cd(value_5, False)
                local_t2p_l200_41909c15b8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l200_41909c15b8_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l200_41909c15b8_6
                value_9 = _storage._read_tag_1ace6f09ebc9cd(value_8, _roots.operands[-1])
                value_10 = value_9 == 31
                if value_10:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l201_6cec617665_10 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_12 = local_t2p_l201_6cec617665_10
                                    value_13 = local_t2p_l200_41909c15b8_6
                                    if value_13.tag != 31:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.cells[0].get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = len(value_15.cells)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    value_18 = float(value_17)
                                    value_19 = value_12 < value_18
                                    value_20 = value_19
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_20:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_21 = local_t2p_l200_41909c15b8_6
                                            if value_21.tag != 31:
                                                raise PortableFault(1, None)
                                            value_22 = value_21.cells[0].get()
                                            if value_22 is None:
                                                raise PortableFault(1, None)
                                            value_23 = value_22.get()
                                            value_24 = local_t2p_l201_6cec617665_10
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
                                            local_t2p_l202_29620d5fd4_27 = value_27
                                            _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_27)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_29 = local_t2p_l202_29620d5fd4_27
                                            if value_29 is None:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                                            value_32 = value_31
                                            if value_31:
                                                value_33 = local_t2p_l202_29620d5fd4_27
                                                if value_33 is None:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                                value_36 = local_t2p_l199_7c77063e68_1.get()
                                                value_37 = value_35 == value_36
                                                value_32 = value_37
                                            if value_32:
                                                def value_38():
                                                    nonlocal local_t2p_l201_6cec617665_10
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l201_6cec617665_10
                                                        return (value_39,)
                                                _forwarded = value_38()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_40 = local_t2p_l201_6cec617665_10
                                        value_41 = value_40 + 1.0
                                        local_t2p_l201_6cec617665_10 = value_41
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
            try:
                value_42 = -(1.0)
                return value_42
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

def fn_t2p_rt_core_ts_diagnosticFunctionName_41_84471abba9(state, local_t2p_l298_485020c907_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_diagnosticFunctionName_41_84471abba9"
    with state._heap.frame(state, (local_t2p_l298_485020c907_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l298_485020c907_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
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
                value_5 = local_t2p_l298_485020c907_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                local_t2p_l299_75376850f1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l299_75376850f1_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l299_75376850f1_9
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                value_13 = value_12 == 5
                if value_13:
                    try:
                        value_14 = local_t2p_l299_75376850f1_9
                        if value_14.tag != 5:
                            raise PortableFault(1, None)
                        value_15 = value_14.cells[0].get()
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
                value_16 = local_t2p_l299_75376850f1_9
                value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                if value_18:
                    try:
                        value_19 = local_t2p_l299_75376850f1_9
                        if value_19.tag != 4:
                            raise PortableFault(1, None)
                        value_20 = value_19.cells[0].get()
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
                value_21 = local_t2p_l299_75376850f1_9
                value_22 = _storage._read_tag_1ace6f09ebc9cd(value_21, _roots.operands[-1])
                value_23 = value_22 == 7
                if value_23:
                    try:
                        value_24 = local_t2p_l299_75376850f1_9
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24.cells[0].get()
                        return value_25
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
                value_26 = local_t2p_l299_75376850f1_9
                value_27 = _storage._read_tag_1ace6f09ebc9cd(value_26, _roots.operands[-1])
                value_28 = value_27 == 9
                if value_28:
                    try:
                        value_29 = local_t2p_l299_75376850f1_9
                        if value_29.tag != 9:
                            raise PortableFault(1, None)
                        value_30 = value_29.cells[0].get()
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
                value_31 = local_t2p_l299_75376850f1_9
                value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, _roots.operands[-1])
                value_33 = value_32 == 10
                if value_33:
                    try:
                        value_34 = local_t2p_l299_75376850f1_9
                        if value_34.tag != 10:
                            raise PortableFault(1, None)
                        value_35 = value_34.cells[0].get()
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
                value_36 = local_t2p_l299_75376850f1_9
                value_37 = _storage._read_tag_1ace6f09ebc9cd(value_36, _roots.operands[-1])
                value_38 = value_37 == 11
                if value_38:
                    try:
                        value_39 = local_t2p_l299_75376850f1_9
                        if value_39.tag != 11:
                            raise PortableFault(1, None)
                        value_40 = value_39.cells[0].get()
                        return value_40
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
                value_41 = local_t2p_l299_75376850f1_9
                value_42 = _storage._read_tag_1ace6f09ebc9cd(value_41, _roots.operands[-1])
                value_43 = value_42 == 8
                if value_43:
                    try:
                        value_44 = local_t2p_l299_75376850f1_9
                        if value_44.tag != 8:
                            raise PortableFault(1, None)
                        value_45 = value_44.cells[0].get()
                        return value_45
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

_linked_fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b = False
def fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b"
    global _linked_fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b, unit_4d89f1d7a209, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b = True
    with state._heap.frame(state, (local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_4)
                if value_5:
                    value_6 = "function"
                else:
                    value_6 = "object"
                local_t2p_l315_124c45f2b1_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l314_1c638b37ab_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_9)
                value_11 = value_10 + "' of "
                value_12 = "Cannot assign to read only property '" + value_11
                value_13 = local_t2p_l315_124c45f2b1_6
                value_14 = value_13 + " '"
                value_15 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, value_16)
                value_18 = value_17 + "'"
                value_19 = value_14 + value_18
                value_20 = value_12 + value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_word_53183____f166bd48df(state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_word_53183____f166bd48df"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l362_879b73cb89_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = local_t2p_l363_609a962c3d_1.get()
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
            value_9 = local_t2p_l362_879b73cb89_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = local_t2p_l363_609a962c3d_1.get()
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
            value_18 = local_t2p_l362_879b73cb89_0.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18.get()
            value_20 = local_t2p_l363_609a962c3d_1.get()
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
            value_27 = local_t2p_l362_879b73cb89_0.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27.get()
            value_29 = local_t2p_l363_609a962c3d_1.get()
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
            state._heap.poll((state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4 = False
def fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4(state, local_t2p_l465_674f3ec0aa_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4"
    global _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4 = True
    with state._heap.frame(state, (local_t2p_l465_674f3ec0aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l465_674f3ec0aa_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l465_674f3ec0aa_0.get()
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
                    value_11 = value_10 != 3
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: array freeze needs array storage")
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
                value_14 = None
                try:
                    value_16 = local_t2p_l465_674f3ec0aa_0.get()
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                    if value_19.tag != 3:
                        raise PortableFault(1, None)
                    value_20 = value_19.cells[2].get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_15 = value_21
                except PortableFault as value_22:
                    value_14 = value_22
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l465_674f3ec0aa_0.get()
                    if value_25.tag != 7:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    value_28 = (value_27._fields[5].get() if value_27._addressed & (1 << 5) else value_27._fields[5])
                    if value_28.tag != 3:
                        raise PortableFault(1, None)
                    value_29 = value_28.cells[2].get()
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    value_24 = value_30
                except PortableFault as value_31:
                    value_23 = value_31
                    value_24 = None
                if value_23 is not None:
                    raise value_23
                value_24._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l465_674f3ec0aa_0.get()
                    if value_34.tag != 7:
                        raise PortableFault(1, None)
                    value_35 = value_34._read(0)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                    if value_37.tag != 3:
                        raise PortableFault(1, None)
                    value_38 = value_37.cells[2].get()
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_33 = value_39
                except PortableFault as value_40:
                    value_32 = value_40
                    value_33 = None
                if value_32 is not None:
                    raise value_32
                value_33._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = None
                try:
                    value_43 = local_t2p_l465_674f3ec0aa_0.get()
                    if value_43.tag != 7:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_42 = value_45
                except PortableFault as value_46:
                    value_41 = value_46
                    value_42 = None
                if value_41 is not None:
                    raise value_41
                value_42._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l466_b2a921a891_46 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_48 = local_t2p_l466_b2a921a891_46
                            value_49 = local_t2p_l465_674f3ec0aa_0.get()
                            if value_49.tag != 7:
                                raise PortableFault(1, None)
                            value_50 = value_49._read(0)
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = len(value_53.cells)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            value_56 = float(value_55)
                            value_57 = value_48 < value_56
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
                                value_59 = None
                                try:
                                    value_61 = local_t2p_l465_674f3ec0aa_0.get()
                                    if value_61.tag != 7:
                                        raise PortableFault(1, None)
                                    value_62 = value_61._read(0)
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    value_66 = local_t2p_l466_b2a921a891_46
                                    value_67 = value_66
                                    if math.isnan(value_67):
                                        value_67 = 0
                                    elif math.isinf(value_67):
                                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                    else:
                                        value_67 = int(value_67)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    if value_68 < 0 or value_68 >= len(value_65.cells):
                                        raise PortableFault(1, None)
                                    value_69 = value_65.cells[value_68].get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_60 = value_70
                                except PortableFault as value_71:
                                    value_59 = value_71
                                    value_60 = None
                                if value_59 is not None:
                                    raise value_59
                                value_60._cell(7).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l465_674f3ec0aa_0.get()
                                _stmt_stack[-1].append(value_72)
                                if value_72.tag != 7:
                                    raise PortableFault(1, None)
                                value_73 = value_72._read(0)
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                _stmt_stack[-1].append(value_75)
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l466_b2a921a891_46
                                value_78 = value_77
                                if math.isnan(value_78):
                                    value_78 = 0
                                elif math.isinf(value_78):
                                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                else:
                                    value_78 = int(value_78)
                                value_79 = int(value_78) & ((1 << 64) - 1)
                                if value_79 < 0 or value_79 >= len(value_76.cells):
                                    raise PortableFault(1, None)
                                value_80 = value_76.cells[value_79].get()
                                _stmt_stack[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                                value_83 = not (value_82)
                                if value_83:
                                    try:
                                        value_84 = None
                                        try:
                                            value_86 = local_t2p_l465_674f3ec0aa_0.get()
                                            if value_86.tag != 7:
                                                raise PortableFault(1, None)
                                            value_87 = value_86._read(0)
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
                                            if value_89 is None:
                                                raise PortableFault(1, None)
                                            value_90 = value_89.get()
                                            value_91 = local_t2p_l466_b2a921a891_46
                                            value_92 = value_91
                                            if math.isnan(value_92):
                                                value_92 = 0
                                            elif math.isinf(value_92):
                                                value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                            else:
                                                value_92 = int(value_92)
                                            value_93 = int(value_92) & ((1 << 64) - 1)
                                            if value_93 < 0 or value_93 >= len(value_90.cells):
                                                raise PortableFault(1, None)
                                            value_94 = value_90.cells[value_93].get()
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_85 = value_95
                                        except PortableFault as value_96:
                                            value_84 = value_96
                                            value_85 = None
                                        if value_84 is not None:
                                            raise value_84
                                        value_85._cell(6).value = False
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
                                value_97 = local_t2p_l466_b2a921a891_46
                                value_98 = value_97 + 1.0
                                local_t2p_l466_b2a921a891_46 = value_98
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

def fn_t2p_rt_core_ts_numberKey_64073____6b5fbe2866(state, local_t2p_l472_0e053d156a_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_numberKey_64073____6b5fbe2866"
    with state._heap.frame(state, (local_t2p_l472_0e053d156a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l472_0e053d156a_0.get()
                        local_t2p_l473_c953517ffb_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = local_t2p_l473_c953517ffb_2
                    value_5 = value_4 == 0.0
                    if value_5:
                        value_6 = "0"
                    else:
                        value_7 = local_t2p_l473_c953517ffb_2
                        value_8 = _roots.keep(_t2p_float_text(value_7, 64, "Decimal"))
                        value_6 = value_8
                    value_9 = _roots.keep(value_6)
                value_10 = value_9 + ""
                value_11 = "" + value_10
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48 = False
def fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralNew_64921___9b01878b48 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l479_05409d6a8c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l479_05409d6a8c_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_5)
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da = False
def fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da(state, local_t2p_l480_3616a0eccc_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_64992__a4209528da = True
    with state._heap.frame(state, (local_t2p_l480_3616a0eccc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_5)
                value_7 = value_6 + 1.0
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsArraySetLength_59344____725bdbae55(state, value_3, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, local_t2p_l605_f3210bc4db_0):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922 = True
    with state._heap.frame(state, (local_t2p_l605_f3210bc4db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l605_f3210bc4db_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_a7215c193f.get()
                    _stmt_stack[-1].append(value_4)
                    value_3 = value_4
                else:
                    value_5 = state.global_t2p_rt_core_ts_generatorFunctionPrototyp_ac55277b23.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                local_t2p_l606_548bfca67e_5 = value_3
                _roots.scopes[-1].append(local_t2p_l606_548bfca67e_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l606_548bfca67e_5
                value_8 = value_7.tag
                value_9 = value_8 != 0
                if value_9:
                    try:
                        value_10 = local_t2p_l606_548bfca67e_5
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
                value_11 = local_t2p_l605_f3210bc4db_0.get()
                if value_11:
                    value_12 = "AsyncGeneratorFunction"
                else:
                    value_12 = "GeneratorFunction"
                local_t2p_l607_d1388aeabe_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = value_20
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_21,))
                _stmt_stack[-1].append(value_22)
                local_t2p_l608_0813a5c274_22 = value_22
                _roots.scopes[-1].append(local_t2p_l608_0813a5c274_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68(state)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l607_d1388aeabe_12
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, [value_27])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_25, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = value_30
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_31,))
                _stmt_stack[-1].append(value_32)
                local_t2p_l609_8eb6f84026_32 = value_32
                _roots.scopes[-1].append(local_t2p_l609_8eb6f84026_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l608_0813a5c274_22
                value_35 = value_34.tag
                value_36 = value_35 != 7
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l609_8eb6f84026_32
                    value_39 = value_38.tag
                    value_40 = value_39 != 7
                    value_37 = value_40
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_41)
                        state._heap.poll()
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_42 = local_t2p_l609_8eb6f84026_32
                if value_42.tag != 7:
                    raise PortableFault(1, None)
                value_43 = value_42._read(0)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l607_d1388aeabe_12
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(1.0)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_44, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l609_8eb6f84026_32
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("prototype")
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l608_0813a5c274_22
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_51, value_52, value_54, value_55, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l608_0813a5c274_22
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = value_59._read(0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("constructor")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l609_8eb6f84026_32
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_61, value_62, value_64, value_65, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l608_0813a5c274_22
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = value_69._read(0)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l607_d1388aeabe_12
                value_73 = value_72 + ".prototype"
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_71, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l609_8eb6f84026_32
                if value_76.tag != 7:
                    raise PortableFault(1, None)
                value_77 = value_76._read(0)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l607_d1388aeabe_12
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_78, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l605_f3210bc4db_0.get()
                if value_82:
                    try:
                        value_83 = local_t2p_l608_0813a5c274_22
                        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_a7215c193f.value = value_83
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    try:
                        value_84 = local_t2p_l608_0813a5c274_22
                        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_ac55277b23.value = value_84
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
                value_85 = local_t2p_l608_0813a5c274_22
                _roots.operands[0].append(value_85)
                return value_85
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

_linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393 = False
def fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, local_t2p_l665_f03452befc_0, local_t2p_l666_e16dd55cc3_1, local_t2p_l667_78a377b956_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393"
    global _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393 = True
    with state._heap.frame(state, (local_t2p_l665_f03452befc_0, local_t2p_l666_e16dd55cc3_1, local_t2p_l667_78a377b956_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l667_78a377b956_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 1
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l667_78a377b956_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_9)
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: nonconstructible class heritage needs its original evaluation diagnostic")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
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
                value_14 = local_t2p_l667_78a377b956_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.tag
                value_16 = value_15 == 1
                if value_16:
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_18)
                    state._heap.poll()
                    value_17 = value_18
                else:
                    value_19 = local_t2p_l667_78a377b956_2.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell("prototype")
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_17 = value_22
                local_t2p_l668_105b601752_22 = value_17
                _roots.scopes[-1].append(local_t2p_l668_105b601752_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l668_105b601752_22
                value_25 = value_24.tag
                value_26 = value_25 != 7
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l668_105b601752_22
                    value_29 = value_28.tag
                    value_30 = value_29 != 1
                    value_27 = value_30
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("t2p: invalid superclass prototype needs its original evaluation diagnostic")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_31)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l665_f03452befc_0.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l666_e16dd55cc3_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l667_78a377b956_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l668_105b601752_22
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_40, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_classWithPrototype_88237__03f1d99b23(state, value_34, value_36, value_38, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l669_b5eb9cb06d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l669_b5eb9cb06d_45
                value_48 = value_47.tag
                value_49 = value_48 == 7
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l669_b5eb9cb06d_45
                        if value_51.tag != 7:
                            raise PortableFault(1, None)
                        value_52 = value_51._read(0)
                        _stmt_stack[-1].append(value_52)
                        if not isinstance(value_50, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_50.check(state._heap, value_52, 1, "t2p: invalid weak-table handle")
                        value_50.set_entry(value_52, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_53 = local_t2p_l669_b5eb9cb06d_45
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

_linked_fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa = False
def fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, local_t2p_l695_c036deef79_4):
    "Generated function: fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa"
    global _linked_fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa = True
    with state._heap.frame(state, (local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, local_t2p_l695_c036deef79_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l691_23161ab220_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l691_23161ab220_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l692_134db50d7d_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l693_291882e2f9_2.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_10, value_12, value_14)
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
                value_16 = local_t2p_l695_c036deef79_4.get()
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: this noncallable source expression needs its original callsite diagnostic")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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
                value_20 = local_t2p_l694_4663863b8a_3.get()
                value_21 = value_20 + " is not a function"
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_superResult_100266____109d815536 = False
def fn_t2p_rt_core_ts_superResult_100266____109d815536(state, local_t2p_l770_844ab64cac_0, local_t2p_l771_ef86241590_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_superResult_100266____109d815536"
    global _linked_fn_t2p_rt_core_ts_superResult_100266____109d815536, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_superResult_100266____109d815536:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_superResult_100266____109d815536 = True
    with state._heap.frame(state, (local_t2p_l770_844ab64cac_0, local_t2p_l771_ef86241590_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l770_844ab64cac_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l770_844ab64cac_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = local_t2p_l771_ef86241590_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                    value_12 = not (value_11)
                    value_6 = value_12
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: replacement super receivers need the derived this/newTarget protocol")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29 = False
def fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29(state, local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1):
    "Generated function: fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29"
    global _linked_fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29 = True
    with state._heap.frame(state, (local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l776_8a3d472d54_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_4)
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = False
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
                        _stmt_stack[-1].append(value_8)
                        state._heap.poll()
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
                value_9 = local_t2p_l777_73013fae5a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l776_8a3d472d54_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a(state, value_13, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                state._heap.poll()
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

def fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, local_t2p_l860_be2c5d7a16_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6"
    with state._heap.frame(state, (local_t2p_l860_be2c5d7a16_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l860_be2c5d7a16_0.get()
                _stmt_stack[-1].append(value_2)
                raise _Thrown("_exception_e18b50ad06c684", value_2, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9 = False
def fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, local_t2p_l864_9b48ecaf9c_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9"
    global _linked_fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9 = True
    with state._heap.frame(state, (local_t2p_l864_9b48ecaf9c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l864_9b48ecaf9c_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_7)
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

_linked_fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286 = False
def fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, local_t2p_l878_8a378dbd45_0, local_t2p_l879_00509f165a_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286"
    global _linked_fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286 = True
    with state._heap.frame(state, (local_t2p_l878_8a378dbd45_0, local_t2p_l879_00509f165a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l878_8a378dbd45_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l879_00509f165a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1 = False
def fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1(state, local_t2p_l901_5009d65922_0, local_t2p_l902_a41dcfb6d4_1):
    "Generated function: fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1"
    global _linked_fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolKeyFor_120408____67214f38d1 = True
    with state._heap.frame(state, (local_t2p_l901_5009d65922_0, local_t2p_l902_a41dcfb6d4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l902_a41dcfb6d4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l903_d57d2019b6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l903_d57d2019b6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l903_d57d2019b6_6
                value_9 = value_8.tag
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l903_d57d2019b6_6
                        value_12 = value_11.tag
                        value_13 = value_12 == 7
                        if value_13:
                            value_14 = "#<Object>"
                        else:
                            value_15 = local_t2p_l903_d57d2019b6_6
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_16)
                            value_14 = value_17
                        local_t2p_l904_e7b9d7ae21_17 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l903_d57d2019b6_6
                        value_20 = value_19.tag
                        value_21 = value_20 == 7
                        if value_21:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l903_d57d2019b6_6
                                    if value_22.tag != 7:
                                        raise PortableFault(1, None)
                                    value_23 = value_22._read(0)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                                    value_26 = _storage._copy_1ace6f09ebc9cd(value_25, False)
                                    local_t2p_l905_9650a0a178_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l905_9650a0a178_26)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l903_d57d2019b6_6
                                    if value_28.tag != 7:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _reference_identity(value_29) == _reference_identity(value_30)
                                    value_32 = value_31
                                    if not value_31:
                                        value_33 = local_t2p_l905_9650a0a178_26
                                        value_34 = _storage._read_tag_1ace6f09ebc9cd(value_33, _roots.operands[-1])
                                        value_35 = value_34 == 21
                                        value_36 = value_35
                                        if value_35:
                                            value_37 = local_t2p_l905_9650a0a178_26
                                            if value_37.tag != 21:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.cells[0].get()
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = value_38.tag
                                            value_40 = value_39 == 6
                                            value_36 = value_40
                                        value_32 = value_36
                                    if value_32:
                                        def value_41():
                                            nonlocal local_t2p_l904_e7b9d7ae21_17
                                            try:
                                                local_t2p_l904_e7b9d7ae21_17 = "[object Symbol]"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_41()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = local_t2p_l904_e7b9d7ae21_17
                        value_43 = value_42 + " is not a symbol"
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_44)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l906_90092b2cc7_45 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_47 = local_t2p_l906_90092b2cc7_45
                            value_48 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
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
                                value_55 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l906_90092b2cc7_45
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
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l903_d57d2019b6_6
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_63, value_65)
                                if value_66:
                                    with _roots.heap.statement_context:
                                        value_67 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l906_90092b2cc7_45
                                        value_70 = value_69
                                        if math.isnan(value_70):
                                            value_70 = 0
                                        elif math.isinf(value_70):
                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                        else:
                                            value_70 = int(value_70)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                            raise PortableFault(1, None)
                                        value_72 = value_68.cells[value_71].get()
                                        _stmt_stack[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                        value_75 = value_74
                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                        _stmt_stack[-1].append(value_76)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_76)
                                        return value_76
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_77 = local_t2p_l906_90092b2cc7_45
                                value_78 = value_77 + 1.0
                                local_t2p_l906_90092b2cc7_45 = value_78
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_79)
                state._heap.poll()
                _roots.operands[0].append(value_79)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b = False
def fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, local_t2p_l940_d44095e315_0):
    "Generated function: fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b"
    global _linked_fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b = True
    with state._heap.frame(state, (local_t2p_l940_d44095e315_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l940_d44095e315_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l940_d44095e315_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 6
                    value_5 = value_8
                if value_5:
                    try:
                        value_9 = local_t2p_l940_d44095e315_0.get()
                        _roots.operands[0].append(value_9)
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
                value_10 = local_t2p_l940_d44095e315_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("string")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l941_c4eb588b19_13 = value_13
                _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l941_c4eb588b19_13
                value_16 = value_15.tag
                value_17 = value_16 == 6
                if value_17:
                    value_19 = local_t2p_l941_c4eb588b19_13
                    value_18 = value_19
                else:
                    value_20 = local_t2p_l941_c4eb588b19_13
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_21)
                    value_23 = value_22
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                    _stmt_stack[-1].append(value_24)
                    state._heap.poll()
                    value_18 = value_24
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

def fn_t2p_rt_core_ts_jsDefineComputedMethod_12_564808f3e0(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedMethod_12_564808f3e0"
    with state._heap.frame(state, (local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l955_ed4038ec66_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l956_b36f784e82_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l957_c869e195b8_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l958_98f1915cd5_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a(state, value_6, value_8, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a = False
def fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a(state, local_t2p_l969_1e297a988f_0, local_t2p_l970_28eefd140d_1, local_t2p_l971_7d5ffef7e2_2, local_t2p_l972_aad8dd7193_3, local_t2p_l973_88efa1536a_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a"
    global _linked_fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a = True
    with state._heap.frame(state, (local_t2p_l969_1e297a988f_0, local_t2p_l970_28eefd140d_1, local_t2p_l971_7d5ffef7e2_2, local_t2p_l972_aad8dd7193_3, local_t2p_l973_88efa1536a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l969_1e297a988f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l971_7d5ffef7e2_2.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 != 7
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: computed method needs an object and callable")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                value_15 = local_t2p_l971_7d5ffef7e2_2.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l970_28eefd140d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l972_aad8dd7193_3.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNameComputedCallable_12_a0c1a8d287(state, value_17, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l972_aad8dd7193_3.get()
                value_24 = value_23 == "get"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l969_1e297a988f_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25.tag != 7:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l970_28eefd140d_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l971_7d5ffef7e2_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_32)
                        state._heap.poll()
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l973_88efa1536a_4.get()
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8(state, value_27, value_29, value_31, value_33, value_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_37 = local_t2p_l972_aad8dd7193_3.get()
                        value_38 = value_37 == "set"
                        if value_38:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l969_1e297a988f_0.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39.tag != 7:
                                    raise PortableFault(1, None)
                                value_40 = value_39._read(0)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l970_28eefd140d_1.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_44)
                                state._heap.poll()
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l971_7d5ffef7e2_2.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l973_88efa1536a_4.get()
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8(state, value_41, value_43, value_45, value_47, value_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_51 = local_t2p_l969_1e297a988f_0.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51.tag != 7:
                                    raise PortableFault(1, None)
                                value_52 = value_51._read(0)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l970_28eefd140d_1.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l971_7d5ffef7e2_2.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l973_88efa1536a_4.get()
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(True)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(True)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_53, value_55, value_57, value_59, value_60, value_61)
                            except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7 = False
def fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7"
    global _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7, unit_73e301235121, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7 = True
    with state._heap.frame(state, (local_t2p_l978_83591d0c96_0, local_t2p_l979_34bd622c05_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l978_83591d0c96_0.get()
                local_t2p_l980_a8ab78fe8b_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l980_a8ab78fe8b_3.get()
                        value_6 = value_5.tag
                        value_7 = value_6 == 7
                        value_8 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_8:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l980_a8ab78fe8b_3.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                            _stmt_stack[-1].append(value_12)
                            value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                            value_14 = value_13 == 1
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l980_a8ab78fe8b_3.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = local_t2p_l979_34bd622c05_1.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxyHas_249732____ee438da6e8(state, value_16, value_18)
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
                            value_20 = local_t2p_l980_a8ab78fe8b_3.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l979_34bd622c05_1.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32247_1ba8e9fb3d(state, value_21, value_23)
                            if value_24:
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
                            value_25 = local_t2p_l980_a8ab78fe8b_3.get()
                            _stmt_stack[-1].append(value_25)
                            if value_25.tag != 7:
                                raise PortableFault(1, None)
                            value_26 = value_25._read(0)
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[5].get() if value_27._addressed & (1 << 5) else value_27._fields[5])
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                            value_30 = value_29 == 33
                            value_31 = value_30
                            if value_30:
                                value_32 = local_t2p_l980_a8ab78fe8b_3.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32.tag != 7:
                                    raise PortableFault(1, None)
                                value_33 = value_32._read(0)
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[5].get() if value_34._addressed & (1 << 5) else value_34._fields[5])
                                _stmt_stack[-1].append(value_35)
                                if value_35.tag != 33:
                                    raise PortableFault(1, None)
                                value_36 = value_35.cells[0].get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l979_34bd622c05_1.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_37, value_39)
                                value_41 = -(1.0)
                                value_42 = value_40 == value_41
                                value_31 = value_42
                            if value_31:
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
                            value_43 = local_t2p_l980_a8ab78fe8b_3.get()
                            _stmt_stack[-1].append(value_43)
                            if value_43.tag != 7:
                                raise PortableFault(1, None)
                            value_44 = value_43._read(0)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l980_a8ab78fe8b_3.value = value_46
                        except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2(state, local_t2p_l1044_8a09be45bd_0):
    "Generated function: fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2"
    with state._heap.frame(state, (local_t2p_l1044_8a09be45bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1044_8a09be45bd_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1045_ab2d5a769b_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1045_ab2d5a769b_5)
                    value_8 = value_7
                local_t2p_l1046_8a5979f102_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l1047_ebda1aa032_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1047_ebda1aa032_10)
                    value_13 = value_12
                local_t2p_l1048_766e164b27_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1048_766e164b27_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_15 = local_t2p_l1046_8a5979f102_8
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_19 > 0.0
                    value_21 = value_20
                    if value_20:
                        value_22 = local_t2p_l1046_8a5979f102_8
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = 0.0
                        if math.isnan(value_24):
                            value_24 = 0
                        elif math.isinf(value_24):
                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                        else:
                            value_24 = int(value_24)
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        if value_25 < 0 or value_25 >= len(value_23.cells):
                            raise PortableFault(1, None)
                        value_26 = value_23.cells[value_25].get()
                        value_27 = value_26 == 45.0
                        value_21 = value_27
                    if value_21:
                        value_28 = 1.0
                    else:
                        value_28 = 0.0
                    local_t2p_l1049_1a0bc7ea77_28 = value_28
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_30 = local_t2p_l1049_1a0bc7ea77_28
                            value_31 = local_t2p_l1046_8a5979f102_8
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_30 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l1048_766e164b27_13
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1046_8a5979f102_8
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l1049_1a0bc7ea77_28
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
                                value_46 = value_45 - 48.0
                                value_47 = value_39.capacity
                                try:
                                    value_39.cells.append(_Cell(value_46))
                                    value_48 = len(value_39.cells)
                                    value_39.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                    if value_39.capacity != value_47:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_49 = local_t2p_l1049_1a0bc7ea77_28
                                value_50 = value_49 + 1.0
                                local_t2p_l1049_1a0bc7ea77_28 = value_50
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
                value_51 = local_t2p_l1048_766e164b27_13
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

_linked_fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec = False
def fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec(state, local_t2p_l1208_bb5100fe78_0):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec"
    global _linked_fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec, unit_8bbb157562b1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsBigIntNot_156623____df8e88b1ec = True
    with state._heap.frame(state, (local_t2p_l1208_bb5100fe78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1208_bb5100fe78_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l1209_2e2e786e38_4 = value_4
                _roots.scopes[-1].append(local_t2p_l1209_2e2e786e38_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1209_2e2e786e38_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = not (value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1209_2e2e786e38_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Cell(1.0)
                        value_17 = _Vector([value_16], 1)
                        local_t2p_l1210_f2562269ef_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l1210_f2562269ef_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba(state, value_10, value_14, value_15, value_21)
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

def fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, local_t2p_l1253_e44fae6421_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringLength_161128____511998c175"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1253_e44fae6421_0.get()
            value_3 = len(value_2.encode('utf-16-le')) // 2
            value_4 = int(value_3) & ((1 << 64) - 1)
            value_5 = float(value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1253_e44fae6421_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d = False
def fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d(state, local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1):
    "Generated function: fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d"
    global _linked_fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d = True
    with state._heap.frame(state, (local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1351_23c3010850_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("substring")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1353_bd557e7b70_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1353_bd557e7b70_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1352_e7558644dc_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1353_bd557e7b70_6
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_14, value_15, value_21)
                local_t2p_l1354_a2d2b0bb8e_22 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1352_e7558644dc_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1355_cc238665f7_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1355_cc238665f7_27
                value_30 = value_29.tag
                value_31 = value_30 == 0
                if value_31:
                    value_33 = local_t2p_l1353_bd557e7b70_6
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = len(value_34.cells)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = float(value_36)
                    value_32 = value_37
                else:
                    value_38 = local_t2p_l1355_cc238665f7_27
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_39)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(0.0)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l1353_bd557e7b70_6
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = len(value_44.cells)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    value_47 = float(value_46)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_41, value_42, value_48)
                    value_32 = value_49
                local_t2p_l1356_f950d85c5f_49 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1354_a2d2b0bb8e_22
                value_52 = local_t2p_l1356_f950d85c5f_49
                value_53 = value_51 < value_52
                if value_53:
                    value_55 = local_t2p_l1353_bd557e7b70_6
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l1354_a2d2b0bb8e_22
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l1356_f950d85c5f_49
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_56, value_58, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_54 = value_61
                else:
                    value_62 = local_t2p_l1353_bd557e7b70_6
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l1356_f950d85c5f_49
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1354_a2d2b0bb8e_22
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_63, value_65, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_54 = value_68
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_padUnits_170333____af49334454 = False
def fn_t2p_rt_core_ts_padUnits_170333____af49334454(state, local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1, local_t2p_l1380_0cf11bbdad_2, local_t2p_l1381_01a430b33d_3):
    "Generated function: fn_t2p_rt_core_ts_padUnits_170333____af49334454"
    global _linked_fn_t2p_rt_core_ts_padUnits_170333____af49334454, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_padUnits_170333____af49334454:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_padUnits_170333____af49334454 = True
    with state._heap.frame(state, (local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1, local_t2p_l1380_0cf11bbdad_2, local_t2p_l1381_01a430b33d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1378_074fdf6454_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1380_0cf11bbdad_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_6, value_8)
                local_t2p_l1382_39d7107cdb_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l1382_39d7107cdb_9
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l1383_af411e62a2_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1383_af411e62a2_14)
                    value_17 = value_16
                local_t2p_l1384_fdd4fd397e_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1384_fdd4fd397e_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1379_4a04cc4616_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_23)
                local_t2p_l1385_7ba36f6e3a_24 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1385_7ba36f6e3a_24
                value_27 = local_t2p_l1384_fdd4fd397e_17
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_26 <= value_31
                if value_32:
                    try:
                        value_33 = local_t2p_l1382_39d7107cdb_9
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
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
                value_36 = local_t2p_l1379_4a04cc4616_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l1386_3afbee3b07_39 = value_39
                _roots.scopes[-1].append(local_t2p_l1386_3afbee3b07_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1386_3afbee3b07_39
                value_42 = value_41.tag
                value_43 = value_42 == 0
                if value_43:
                    with _roots.heap.scope_context:
                        try:
                            value_45 = _Cell(32.0)
                            value_46 = _Vector([value_45], 1)
                            local_t2p_l1387_105cce1737_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l1387_105cce1737_46)
                        value_49 = value_48
                    value_44 = value_49
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l1386_3afbee3b07_39
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_51)
                            value_53 = value_52.encode('utf-16-le')
                            def value_54(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_55 = _roots.keep(value_54(value_53))
                            local_t2p_l1388_4c3a0f93fa_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l1388_4c3a0f93fa_55)
                        value_58 = value_57
                    value_44 = value_58
                local_t2p_l1389_9c7da1fcaa_58 = value_44
                _roots.scopes[-1].append(local_t2p_l1389_9c7da1fcaa_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l1389_9c7da1fcaa_58
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = len(value_61.cells)
                value_63 = int(value_62) & ((1 << 64) - 1)
                value_64 = float(value_63)
                value_65 = value_64 == 0.0
                if value_65:
                    try:
                        value_66 = local_t2p_l1382_39d7107cdb_9
                        value_67 = value_66
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _roots.operands[0].append(value_68)
                        return value_68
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
                value_69 = local_t2p_l1385_7ba36f6e3a_24
                value_70 = value_69 > 536870888.0
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_75)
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
                with _roots.heap.scope_context:
                    try:
                        value_77 = _Vector([], 0)
                        local_t2p_l1390_68d6b882e2_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l1390_68d6b882e2_77)
                    value_80 = value_79
                local_t2p_l1391_81777cf70c_80 = value_80
                _roots.scopes[-1].append(local_t2p_l1391_81777cf70c_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_82 = local_t2p_l1385_7ba36f6e3a_24
                value_83 = local_t2p_l1384_fdd4fd397e_17
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                value_88 = value_82 - value_87
                local_t2p_l1392_2607ed0ebc_88 = value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l1381_01a430b33d_3.get()
                value_91 = not (value_90)
                if value_91:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l1393_f40d76a80a_91 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_93 = local_t2p_l1393_f40d76a80a_91
                                    value_94 = local_t2p_l1384_fdd4fd397e_17
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    value_96 = len(value_95.cells)
                                    value_97 = int(value_96) & ((1 << 64) - 1)
                                    value_98 = float(value_97)
                                    value_99 = value_93 < value_98
                                    value_100 = value_99
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_100:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_101 = local_t2p_l1391_81777cf70c_80
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = local_t2p_l1384_fdd4fd397e_17
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1393_f40d76a80a_91
                                        value_106 = value_105
                                        if math.isnan(value_106):
                                            value_106 = 0
                                        elif math.isinf(value_106):
                                            value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                        else:
                                            value_106 = int(value_106)
                                        value_107 = int(value_106) & ((1 << 64) - 1)
                                        if value_107 < 0 or value_107 >= len(value_104.cells):
                                            raise PortableFault(1, None)
                                        value_108 = value_104.cells[value_107].get()
                                        value_109 = value_102.capacity
                                        try:
                                            value_102.cells.append(_Cell(value_108))
                                            value_110 = len(value_102.cells)
                                            value_102.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                            if value_102.capacity != value_109:
                                                value_102.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_111 = local_t2p_l1393_f40d76a80a_91
                                        value_112 = value_111 + 1.0
                                        local_t2p_l1393_f40d76a80a_91 = value_112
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
                try:
                    local_t2p_l1394_5457be2611_112 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_114 = local_t2p_l1394_5457be2611_112
                            value_115 = local_t2p_l1392_2607ed0ebc_88
                            value_116 = value_114 < value_115
                            value_117 = value_116
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_117:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l1391_81777cf70c_80
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118.get()
                                _stmt_stack[-1].append(value_119)
                                value_120 = local_t2p_l1389_9c7da1fcaa_58
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l1394_5457be2611_112
                                value_123 = local_t2p_l1389_9c7da1fcaa_58
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = len(value_124.cells)
                                value_126 = int(value_125) & ((1 << 64) - 1)
                                value_127 = float(value_126)
                                if value_127 == 0.0:
                                    value_128 = float('nan')
                                else:
                                    try:
                                        value_128 = math.fmod(value_122, value_127)
                                    except ValueError:
                                        value_128 = float('nan')
                                value_129 = value_128
                                if math.isnan(value_129):
                                    value_129 = 0
                                elif math.isinf(value_129):
                                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                else:
                                    value_129 = int(value_129)
                                value_130 = int(value_129) & ((1 << 64) - 1)
                                if value_130 < 0 or value_130 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_131 = value_121.cells[value_130].get()
                                value_132 = value_119.capacity
                                try:
                                    value_119.cells.append(_Cell(value_131))
                                    value_133 = len(value_119.cells)
                                    value_119.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                                    if value_119.capacity != value_132:
                                        value_119.owner = object()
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
                                value_134 = local_t2p_l1394_5457be2611_112
                                value_135 = value_134 + 1.0
                                local_t2p_l1394_5457be2611_112 = value_135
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
                value_136 = local_t2p_l1381_01a430b33d_3.get()
                if value_136:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l1395_1bd7a035ca_136 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_138 = local_t2p_l1395_1bd7a035ca_136
                                    value_139 = local_t2p_l1384_fdd4fd397e_17
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    value_141 = len(value_140.cells)
                                    value_142 = int(value_141) & ((1 << 64) - 1)
                                    value_143 = float(value_142)
                                    value_144 = value_138 < value_143
                                    value_145 = value_144
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_145:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_146 = local_t2p_l1391_81777cf70c_80
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l1384_fdd4fd397e_17
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l1395_1bd7a035ca_136
                                        value_151 = value_150
                                        if math.isnan(value_151):
                                            value_151 = 0
                                        elif math.isinf(value_151):
                                            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                        else:
                                            value_151 = int(value_151)
                                        value_152 = int(value_151) & ((1 << 64) - 1)
                                        if value_152 < 0 or value_152 >= len(value_149.cells):
                                            raise PortableFault(1, None)
                                        value_153 = value_149.cells[value_152].get()
                                        value_154 = value_147.capacity
                                        try:
                                            value_147.cells.append(_Cell(value_153))
                                            value_155 = len(value_147.cells)
                                            value_147.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
                                            if value_147.capacity != value_154:
                                                value_147.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_156 = local_t2p_l1395_1bd7a035ca_136
                                        value_157 = value_156 + 1.0
                                        local_t2p_l1395_1bd7a035ca_136 = value_157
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
                value_158 = local_t2p_l1391_81777cf70c_80
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(0.0)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l1391_81777cf70c_80
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161.get()
                _stmt_stack[-1].append(value_162)
                value_163 = len(value_162.cells)
                value_164 = int(value_163) & ((1 << 64) - 1)
                value_165 = float(value_164)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_159, value_160, value_166)
                _stmt_stack[-1].append(value_167)
                _roots.operands[0].append(value_167)
                return value_167
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064 = False
def fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064(state, local_t2p_l1602_96c3d7e989_0, local_t2p_l1603_f1dcd035a8_1):
    "Generated function: fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064"
    global _linked_fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_stringToUpperCase_190224__626ecc6064 = True
    with state._heap.frame(state, (local_t2p_l1602_96c3d7e989_0, local_t2p_l1603_f1dcd035a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1602_96c3d7e989_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81 = False
def fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81(state, local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2):
    "Generated function: fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81"
    global _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1907_658f3b4e81 = True
    with state._heap.frame(state, (local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1608_e83a8139ff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1609_1393d963e2_1.get()
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l1610_c5bb484954_2.get()
                        value_9 = _Cell(value_8)
                        value_10 = _Vector([value_7, value_9], 2)
                        local_t2p_l1611_a7bad2e2da_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1611_a7bad2e2da_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583(state, value_5, value_14)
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

_linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc = False
def fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_86401a3fbc = True
    with state._heap.frame(state, (local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1612_1332455529_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toLocaleUpperCase")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68 = False
def fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68(state, local_t2p_l1658_8720df9d88_0, local_t2p_l1659_bbf23fe095_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68"
    global _linked_fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68 = True
    with state._heap.frame(state, (local_t2p_l1658_8720df9d88_0, local_t2p_l1659_bbf23fe095_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1660_fd26f1426b_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1660_fd26f1426b_5
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1658_8720df9d88_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("length")
                        _stmt_stack[-1].append(value_11)
                        value_12 = 0.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        state._heap.poll()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_10, value_11, value_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1661_52dbb4c987_16 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 == 7
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l1658_8720df9d88_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22.tag != 7:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                    value_27 = value_26 == 3
                    value_21 = value_27
                if value_21:
                    try:
                        value_28 = local_t2p_l1658_8720df9d88_0.get()
                        if value_28.tag != 7:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                        if value_31.tag != 3:
                            raise PortableFault(1, None)
                        value_32 = value_31.cells[2].get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                        local_t2p_l1661_52dbb4c987_16 = value_34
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
                value_35 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1660_fd26f1426b_5
                value_38 = value_37 - 1.0
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_36, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l1662_2eeae88397_40 = value_40
                _roots.scopes[-1].append(local_t2p_l1662_2eeae88397_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        value_44 = local_t2p_l1660_fd26f1426b_5
                        value_45 = value_44 - 1.0
                        local_t2p_l1663_6fcafa651f_45 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l1663_6fcafa651f_45
                    value_48 = value_47 == 0.0
                    if value_48:
                        value_49 = "0"
                    else:
                        value_50 = local_t2p_l1663_6fcafa651f_45
                        value_51 = _roots.keep(_t2p_float_text(value_50, 64, "Decimal"))
                        value_49 = value_51
                    value_52 = _roots.keep(value_49)
                value_53 = "" + value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_core_ts_jsDelete_393073____9158918507(state, value_43, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("length")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1660_fd26f1426b_5
                value_60 = value_59 - 1.0
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                state._heap.poll()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_57, value_58, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = value_65.tag
                value_67 = value_66 == 7
                value_68 = value_67
                if value_67:
                    value_69 = local_t2p_l1658_8720df9d88_0.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69.tag != 7:
                        raise PortableFault(1, None)
                    value_70 = value_69._read(0)
                    _stmt_stack[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
                    _stmt_stack[-1].append(value_72)
                    value_73 = _storage._read_tag_1ace6f09ebc9cd(value_72, _roots.operands[-1])
                    value_74 = value_73 == 3
                    value_68 = value_74
                value_75 = value_68
                if value_68:
                    value_76 = local_t2p_l1661_52dbb4c987_16
                    value_75 = value_76
                if value_75:
                    try:
                        value_77 = None
                        try:
                            value_79 = local_t2p_l1658_8720df9d88_0.get()
                            if value_79.tag != 7:
                                raise PortableFault(1, None)
                            value_80 = value_79._read(0)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
                            if value_82.tag != 3:
                                raise PortableFault(1, None)
                            value_83 = value_82.cells[2].get()
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_78 = value_84
                        except PortableFault as value_85:
                            value_77 = value_85
                            value_78 = None
                        if value_77 is not None:
                            raise value_77
                        value_78._cell(1).value = True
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
                value_86 = local_t2p_l1662_2eeae88397_40
                _roots.operands[0].append(value_86)
                return value_86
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

_linked_fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a = False
def fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a(state, local_t2p_l1708_1a9188ee38_0, local_t2p_l1709_3be538cd91_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a"
    global _linked_fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFilter_199288____4e4cdea90a = True
    with state._heap.frame(state, (local_t2p_l1708_1a9188ee38_0, local_t2p_l1709_3be538cd91_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1708_1a9188ee38_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1710_9db5d9f9de_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1709_3be538cd91_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1711_eff5b67206_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1711_eff5b67206_10.get()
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
                value_15 = local_t2p_l1709_3be538cd91_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1712_3c4a552f24_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1708_1a9188ee38_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1713_0e73cc2573_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1714_0656b8ade9_24 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1715_87f095d5a5_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l1715_87f095d5a5_25
                            value_28 = local_t2p_l1710_9db5d9f9de_5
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
                                            value_31 = local_t2p_l1715_87f095d5a5_25
                                            local_t2p_l1716_01c8f5e0f8_31 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_33 = local_t2p_l1716_01c8f5e0f8_31
                                        value_34 = value_33 == 0.0
                                        if value_34:
                                            value_35 = "0"
                                        else:
                                            value_36 = local_t2p_l1716_01c8f5e0f8_31
                                            value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                            value_35 = value_37
                                        value_38 = _roots.keep(value_35)
                                    value_39 = "" + value_38
                                    value_40 = value_39
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    state._heap.poll()
                                    local_t2p_l1717_aa343da678_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l1708_1a9188ee38_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1717_aa343da678_41.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_44, value_46)
                                    if value_47:
                                        def value_48():
                                            nonlocal local_t2p_l1710_9db5d9f9de_5, local_t2p_l1714_0656b8ade9_24, local_t2p_l1715_87f095d5a5_25
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_49 = local_t2p_l1708_1a9188ee38_0.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l1717_aa343da678_41.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    local_t2p_l1718_b778939fb9_53 = value_53
                                                    _roots.scopes[-1].append(local_t2p_l1718_b778939fb9_53)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_55 = local_t2p_l1711_eff5b67206_10.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = local_t2p_l1712_3c4a552f24_18.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_59 = local_t2p_l1718_b778939fb9_53
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l1715_87f095d5a5_25
                                                            value_62 = value_61
                                                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                                                            _stmt_stack[-1].append(value_63)
                                                            state._heap.poll()
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = local_t2p_l1708_1a9188ee38_0.get()
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _roots.keep(_Vector([value_60, value_64, value_66], 3))
                                                            local_t2p_l1719_f3dbdfe22f_67 = _roots.bind(_Cell(value_67))
                                                        value_69 = _roots.keep(local_t2p_l1719_f3dbdfe22f_67)
                                                        value_70 = value_69
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_56, value_58, value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                                                    if value_74:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l1713_0e73cc2573_23.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_77 = local_t2p_l1714_0656b8ade9_24
                                                                    local_t2p_l1720_a205effc23_77 = value_77
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_79 = local_t2p_l1720_a205effc23_77
                                                                value_80 = value_79 == 0.0
                                                                if value_80:
                                                                    value_81 = "0"
                                                                else:
                                                                    value_82 = local_t2p_l1720_a205effc23_77
                                                                    value_83 = _roots.keep(_t2p_float_text(value_82, 64, "Decimal"))
                                                                    value_81 = value_83
                                                                value_84 = _roots.keep(value_81)
                                                            value_85 = "" + value_84
                                                            value_86 = value_85
                                                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                                            _stmt_stack[-1].append(value_87)
                                                            state._heap.poll()
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = local_t2p_l1718_b778939fb9_53
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_76, value_88, value_90)
                                                        try:
                                                            value_92 = local_t2p_l1714_0656b8ade9_24
                                                            value_93 = value_92 + 1.0
                                                            local_t2p_l1714_0656b8ade9_24 = value_93
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                        value_48()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_94 = local_t2p_l1715_87f095d5a5_25
                                value_95 = value_94 + 1.0
                                local_t2p_l1715_87f095d5a5_25 = value_95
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
                value_96 = local_t2p_l1713_0e73cc2573_23.get()
                _roots.operands[0].append(value_96)
                return value_96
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

_linked_fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131 = False
def fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131(state, local_t2p_l1888_4a70e2bfc5_0, local_t2p_l1889_15e4a43fb1_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131"
    global _linked_fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131 = True
    with state._heap.frame(state, (local_t2p_l1888_4a70e2bfc5_0, local_t2p_l1889_15e4a43fb1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1888_4a70e2bfc5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1888_4a70e2bfc5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: concat primitive boxing needs its source object protocol")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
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
                value_11 = local_t2p_l1888_4a70e2bfc5_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1890_ed09ee3299_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1891_a5f4bf42ff_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_17 = -(1.0)
                    local_t2p_l1892_7e834fefd5_17 = value_17
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l1892_7e834fefd5_17
                            value_20 = local_t2p_l1889_15e4a43fb1_1.get()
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l1892_7e834fefd5_17
                                    value_28 = value_27 < 0.0
                                    if value_28:
                                        value_30 = local_t2p_l1888_4a70e2bfc5_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_29 = value_30
                                    else:
                                        value_31 = local_t2p_l1889_15e4a43fb1_1.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l1892_7e834fefd5_17
                                        value_34 = value_33
                                        if math.isnan(value_34):
                                            value_34 = 0
                                        elif math.isinf(value_34):
                                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                        else:
                                            value_34 = int(value_34)
                                        value_35 = int(value_34) & ((1 << 64) - 1)
                                        if value_35 < 0 or value_35 >= len(value_32.cells):
                                            raise PortableFault(1, None)
                                        value_36 = value_32.cells[value_35].get()
                                        _stmt_stack[-1].append(value_36)
                                        value_29 = value_36
                                    local_t2p_l1893_8b144a1ce0_36 = _roots.bind(_Cell(value_29))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l1894_2c10ac8920_37 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l1893_8b144a1ce0_36.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = value_39.tag
                                    value_41 = value_40 == 7
                                    if value_41:
                                        def value_42():
                                            nonlocal local_t2p_l1891_a5f4bf42ff_15, local_t2p_l1892_7e834fefd5_17, local_t2p_l1894_2c10ac8920_37
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_43 = local_t2p_l1893_8b144a1ce0_36.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = _Cell(value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell("isConcatSpreadable")
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    local_t2p_l1895_7046e2934f_48 = value_48
                                                    _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_48)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_50 = local_t2p_l1895_7046e2934f_48
                                                    value_51 = value_50.tag
                                                    value_52 = value_51 == 0
                                                    if value_52:
                                                        value_54 = local_t2p_l1893_8b144a1ce0_36.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_55)
                                                        value_53 = value_56
                                                    else:
                                                        value_57 = local_t2p_l1895_7046e2934f_48
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                                                        value_53 = value_59
                                                    local_t2p_l1894_2c10ac8920_37 = value_53
                                        value_42()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l1894_2c10ac8920_37
                                    if value_60:
                                        def value_61():
                                            nonlocal local_t2p_l1891_a5f4bf42ff_15, local_t2p_l1892_7e834fefd5_17, local_t2p_l1894_2c10ac8920_37
                                            _stmt_stack.append([])
                                            try:
                                                value_62 = local_t2p_l1893_8b144a1ce0_36.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell("length")
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_66)
                                                local_t2p_l1896_d8e19aa529_67 = value_67
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_69 = local_t2p_l1896_d8e19aa529_67
                                                value_70 = value_69 < 0.0
                                                if value_70:
                                                    try:
                                                        local_t2p_l1896_d8e19aa529_67 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_71 = local_t2p_l1896_d8e19aa529_67
                                                value_72 = local_t2p_l1891_a5f4bf42ff_15
                                                value_73 = 9007199254740991.0 - value_72
                                                value_74 = value_71 > value_73
                                                if value_74:
                                                    with _roots.heap.statement_context:
                                                        value_75 = _Cell("Invalid array length")
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        raise _Return(value_76)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l1897_b3d2fb176d_76 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_78 = local_t2p_l1897_b3d2fb176d_76
                                                            value_79 = local_t2p_l1896_d8e19aa529_67
                                                            value_80 = value_78 < value_79
                                                            value_81 = value_80
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_81:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_82 = local_t2p_l1893_8b144a1ce0_36.get()
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = value_82.tag
                                                                    value_84 = value_83 == 7
                                                                    if value_84:
                                                                        value_86 = local_t2p_l1893_8b144a1ce0_36.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        if value_86.tag != 7:
                                                                            raise PortableFault(1, None)
                                                                        value_87 = value_86._read(0)
                                                                        _stmt_stack[-1].append(value_87)
                                                                        if value_87 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_88 = value_87.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = _storage._copy_1ace6f09ebc9cd(value_89, False)
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_85 = value_90
                                                                    else:
                                                                        value_91 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                                                        _stmt_stack[-1].append(value_91)
                                                                        if value_91 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_92 = value_91.get()
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = (value_92._fields[5].get() if value_92._addressed & (1 << 5) else value_92._fields[5])
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _storage._copy_1ace6f09ebc9cd(value_93, False)
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_85 = value_94
                                                                    local_t2p_l1898_567562dcd4_94 = value_85
                                                                    _roots.scopes[-1].append(local_t2p_l1898_567562dcd4_94)
                                                                with _roots.heap.statement_context:
                                                                    value_96 = local_t2p_l1898_567562dcd4_94
                                                                    value_97 = _storage._read_tag_1ace6f09ebc9cd(value_96, _roots.operands[-1])
                                                                    value_98 = value_97 == 3
                                                                    value_99 = value_98
                                                                    if value_98:
                                                                        value_100 = local_t2p_l1897_b3d2fb176d_76
                                                                        value_101 = local_t2p_l1898_567562dcd4_94
                                                                        if value_101.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_102 = value_101.cells[0].get()
                                                                        _stmt_stack[-1].append(value_102)
                                                                        if value_102 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_103 = value_102.get()
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = len(value_103.cells)
                                                                        value_105 = int(value_104) & ((1 << 64) - 1)
                                                                        value_106 = float(value_105)
                                                                        value_107 = value_100 < value_106
                                                                        value_99 = value_107
                                                                    value_108 = value_99
                                                                    if value_99:
                                                                        value_109 = local_t2p_l1898_567562dcd4_94
                                                                        if value_109.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_110 = value_109.cells[1].get()
                                                                        _stmt_stack[-1].append(value_110)
                                                                        if value_110 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_111 = value_110.get()
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = local_t2p_l1897_b3d2fb176d_76
                                                                        value_113 = value_112
                                                                        if math.isnan(value_113):
                                                                            value_113 = 0
                                                                        elif math.isinf(value_113):
                                                                            value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                                                        else:
                                                                            value_113 = int(value_113)
                                                                        value_114 = int(value_113) & ((1 << 64) - 1)
                                                                        if value_114 < 0 or value_114 >= len(value_111.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_111.cells[value_114].get()
                                                                        value_108 = value_115
                                                                    if value_108:
                                                                        with _roots.heap.statement_context:
                                                                            value_116 = local_t2p_l1890_ed09ee3299_14.get()
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = _Cell(value_116)
                                                                            _stmt_stack[-1].append(value_117)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_118 = local_t2p_l1891_a5f4bf42ff_15
                                                                                    local_t2p_l1899_e0223ac5aa_118 = value_118
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_120 = local_t2p_l1899_e0223ac5aa_118
                                                                                value_121 = value_120 == 0.0
                                                                                if value_121:
                                                                                    value_122 = "0"
                                                                                else:
                                                                                    value_123 = local_t2p_l1899_e0223ac5aa_118
                                                                                    value_124 = _roots.keep(_t2p_float_text(value_123, 64, "Decimal"))
                                                                                    value_122 = value_124
                                                                                value_125 = _roots.keep(value_122)
                                                                            value_126 = "" + value_125
                                                                            value_127 = value_126
                                                                            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                            _stmt_stack[-1].append(value_128)
                                                                            state._heap.poll()
                                                                            value_129 = _Cell(value_128)
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = local_t2p_l1898_567562dcd4_94
                                                                            if value_130.tag != 3:
                                                                                raise PortableFault(1, None)
                                                                            value_131 = value_130.cells[0].get()
                                                                            _stmt_stack[-1].append(value_131)
                                                                            if value_131 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_132 = value_131.get()
                                                                            _stmt_stack[-1].append(value_132)
                                                                            value_133 = local_t2p_l1897_b3d2fb176d_76
                                                                            value_134 = value_133
                                                                            if math.isnan(value_134):
                                                                                value_134 = 0
                                                                            elif math.isinf(value_134):
                                                                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                                            else:
                                                                                value_134 = int(value_134)
                                                                            value_135 = int(value_134) & ((1 << 64) - 1)
                                                                            if value_135 < 0 or value_135 >= len(value_132.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_136 = value_132.cells[value_135].get()
                                                                            _stmt_stack[-1].append(value_136)
                                                                            value_137 = _Cell(value_136)
                                                                            _stmt_stack[-1].append(value_137)
                                                                            value_138 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_117, value_129, value_137)
                                                                    else:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_139 = local_t2p_l1897_b3d2fb176d_76
                                                                                        local_t2p_l1900_6b9eb2f883_139 = value_139
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_141 = local_t2p_l1900_6b9eb2f883_139
                                                                                    value_142 = value_141 == 0.0
                                                                                    if value_142:
                                                                                        value_143 = "0"
                                                                                    else:
                                                                                        value_144 = local_t2p_l1900_6b9eb2f883_139
                                                                                        value_145 = _roots.keep(_t2p_float_text(value_144, 64, "Decimal"))
                                                                                        value_143 = value_145
                                                                                    value_146 = _roots.keep(value_143)
                                                                                value_147 = "" + value_146
                                                                                value_148 = value_147
                                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                                                                _stmt_stack[-1].append(value_149)
                                                                                state._heap.poll()
                                                                                local_t2p_l1901_1e9e4abafe_149 = _roots.bind(_Cell(value_149))
                                                                            with _roots.heap.statement_context:
                                                                                value_151 = local_t2p_l1893_8b144a1ce0_36.get()
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = _Cell(value_151)
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = local_t2p_l1901_1e9e4abafe_149.get()
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = _Cell(value_153)
                                                                                _stmt_stack[-1].append(value_154)
                                                                                value_155 = fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_152, value_154)
                                                                                if value_155:
                                                                                    def value_156():
                                                                                        nonlocal local_t2p_l1891_a5f4bf42ff_15, local_t2p_l1892_7e834fefd5_17, local_t2p_l1894_2c10ac8920_37, local_t2p_l1896_d8e19aa529_67, local_t2p_l1897_b3d2fb176d_76
                                                                                        with _roots.heap.statement_context:
                                                                                            value_157 = local_t2p_l1890_ed09ee3299_14.get()
                                                                                            _stmt_stack[-1].append(value_157)
                                                                                            value_158 = _Cell(value_157)
                                                                                            _stmt_stack[-1].append(value_158)
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_159 = local_t2p_l1891_a5f4bf42ff_15
                                                                                                    local_t2p_l1902_d8903ce474_159 = value_159
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_161 = local_t2p_l1902_d8903ce474_159
                                                                                                value_162 = value_161 == 0.0
                                                                                                if value_162:
                                                                                                    value_163 = "0"
                                                                                                else:
                                                                                                    value_164 = local_t2p_l1902_d8903ce474_159
                                                                                                    value_165 = _roots.keep(_t2p_float_text(value_164, 64, "Decimal"))
                                                                                                    value_163 = value_165
                                                                                                value_166 = _roots.keep(value_163)
                                                                                            value_167 = "" + value_166
                                                                                            value_168 = value_167
                                                                                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            state._heap.poll()
                                                                                            value_170 = _Cell(value_169)
                                                                                            _stmt_stack[-1].append(value_170)
                                                                                            value_171 = local_t2p_l1893_8b144a1ce0_36.get()
                                                                                            _stmt_stack[-1].append(value_171)
                                                                                            value_172 = _Cell(value_171)
                                                                                            _stmt_stack[-1].append(value_172)
                                                                                            value_173 = local_t2p_l1901_1e9e4abafe_149.get()
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            value_174 = _Cell(value_173)
                                                                                            _stmt_stack[-1].append(value_174)
                                                                                            value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_172, value_174)
                                                                                            _stmt_stack[-1].append(value_175)
                                                                                            value_176 = _Cell(value_175)
                                                                                            _stmt_stack[-1].append(value_176)
                                                                                            value_177 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_158, value_170, value_176)
                                                                                    value_156()
                                                                                else:
                                                                                    def value_178():
                                                                                        nonlocal local_t2p_l1891_a5f4bf42ff_15, local_t2p_l1892_7e834fefd5_17, local_t2p_l1894_2c10ac8920_37, local_t2p_l1896_d8e19aa529_67, local_t2p_l1897_b3d2fb176d_76
                                                                                        with _roots.heap.statement_context:
                                                                                            value_179 = local_t2p_l1890_ed09ee3299_14.get()
                                                                                            _stmt_stack[-1].append(value_179)
                                                                                            value_180 = _Cell(value_179)
                                                                                            _stmt_stack[-1].append(value_180)
                                                                                            value_181 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3(state, value_180)
                                                                                    value_178()
                                                                try:
                                                                    value_182 = local_t2p_l1891_a5f4bf42ff_15
                                                                    value_183 = value_182 + 1.0
                                                                    local_t2p_l1891_a5f4bf42ff_15 = value_183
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
                                                                value_184 = local_t2p_l1897_b3d2fb176d_76
                                                                value_185 = value_184 + 1.0
                                                                local_t2p_l1897_b3d2fb176d_76 = value_185
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_61()
                                    else:
                                        def value_186():
                                            nonlocal local_t2p_l1891_a5f4bf42ff_15, local_t2p_l1892_7e834fefd5_17, local_t2p_l1894_2c10ac8920_37
                                            with _roots.heap.statement_context:
                                                value_187 = local_t2p_l1890_ed09ee3299_14.get()
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = _Cell(value_187)
                                                _stmt_stack[-1].append(value_188)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_189 = local_t2p_l1891_a5f4bf42ff_15
                                                        local_t2p_l1903_468bfb5cb5_189 = value_189
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_191 = local_t2p_l1903_468bfb5cb5_189
                                                    value_192 = value_191 == 0.0
                                                    if value_192:
                                                        value_193 = "0"
                                                    else:
                                                        value_194 = local_t2p_l1903_468bfb5cb5_189
                                                        value_195 = _roots.keep(_t2p_float_text(value_194, 64, "Decimal"))
                                                        value_193 = value_195
                                                    value_196 = _roots.keep(value_193)
                                                value_197 = "" + value_196
                                                value_198 = value_197
                                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                                                _stmt_stack[-1].append(value_199)
                                                state._heap.poll()
                                                value_200 = _Cell(value_199)
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = local_t2p_l1893_8b144a1ce0_36.get()
                                                _stmt_stack[-1].append(value_201)
                                                value_202 = _Cell(value_201)
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_188, value_200, value_202)
                                            try:
                                                value_204 = local_t2p_l1891_a5f4bf42ff_15
                                                value_205 = value_204 + 1.0
                                                local_t2p_l1891_a5f4bf42ff_15 = value_205
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_186()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_206 = local_t2p_l1892_7e834fefd5_17
                                value_207 = value_206 + 1.0
                                local_t2p_l1892_7e834fefd5_17 = value_207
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
                value_208 = local_t2p_l1890_ed09ee3299_14.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell("length")
                _stmt_stack[-1].append(value_210)
                value_211 = local_t2p_l1891_a5f4bf42ff_15
                value_212 = value_211
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                _stmt_stack[-1].append(value_213)
                state._heap.poll()
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_209, value_210, value_214)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_216 = local_t2p_l1890_ed09ee3299_14.get()
                _roots.operands[0].append(value_216)
                return value_216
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

_linked_fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849 = False
def fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849(state, local_t2p_l1920_54b69cf605_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849"
    global _linked_fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849 = True
    with state._heap.frame(state, (local_t2p_l1920_54b69cf605_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1920_54b69cf605_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1920_54b69cf605_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_7)
                    value_9 = not (value_8)
                    value_5 = value_9
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1920_54b69cf605_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_11)
                        value_13 = "The comparison function must be either a function or undefined: " + value_12
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a(state, local_t2p_l1954_9e156839e7_0, local_t2p_l1955_a305959a88_1, local_t2p_l1956_42b7cc1990_2, local_t2p_l1957_1d4b5b89c9_3, local_t2p_l1958_64a041347a_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortCopy_216353____4e860e941a"
    with state._heap.frame(state, (local_t2p_l1954_9e156839e7_0, local_t2p_l1955_a305959a88_1, local_t2p_l1956_42b7cc1990_2, local_t2p_l1957_1d4b5b89c9_3, local_t2p_l1958_64a041347a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1955_a305959a88_1.get()
                value_7 = local_t2p_l1957_1d4b5b89c9_3.get()
                value_8 = value_6 < value_7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        try:
                            value_9 = local_t2p_l1958_64a041347a_4.get()
                            value_10 = value_9 - 1.0
                            local_t2p_l1959_956617fd9c_10 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_12 = local_t2p_l1959_956617fd9c_10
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
                                    try:
                                        value_15 = None
                                        try:
                                            value_17 = local_t2p_l1956_42b7cc1990_2.get()
                                            if value_17 is None:
                                                raise PortableFault(1, None)
                                            value_18 = value_17.get()
                                            value_16 = value_18
                                        except PortableFault as value_19:
                                            value_15 = value_19
                                            value_16 = None
                                        value_20 = local_t2p_l1957_1d4b5b89c9_3.get()
                                        value_21 = local_t2p_l1959_956617fd9c_10
                                        value_22 = value_20 + value_21
                                        value_23 = value_22
                                        if math.isnan(value_23):
                                            value_23 = 0
                                        elif math.isinf(value_23):
                                            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                        else:
                                            value_23 = int(value_23)
                                        value_24 = int(value_23) & ((1 << 64) - 1)
                                        value_25 = local_t2p_l1954_9e156839e7_0.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = local_t2p_l1955_a305959a88_1.get()
                                        value_28 = local_t2p_l1959_956617fd9c_10
                                        value_29 = value_27 + value_28
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_26.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_26.cells[value_31].get()
                                        if value_15 is not None:
                                            raise value_15
                                        if value_24 < 0 or value_24 >= len(value_16.cells):
                                            raise PortableFault(1, None)
                                        value_16.cells[value_24].value = value_32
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
                                        value_33 = local_t2p_l1959_956617fd9c_10
                                        value_34 = value_33 - 1.0
                                        local_t2p_l1959_956617fd9c_10 = value_34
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
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l1960_1baf76544d_34 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_36 = local_t2p_l1960_1baf76544d_34
                                    value_37 = local_t2p_l1958_64a041347a_4.get()
                                    value_38 = value_36 < value_37
                                    value_39 = value_38
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_39:
                                    break
                                try:
                                    try:
                                        value_40 = None
                                        try:
                                            value_42 = local_t2p_l1956_42b7cc1990_2.get()
                                            if value_42 is None:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.get()
                                            value_41 = value_43
                                        except PortableFault as value_44:
                                            value_40 = value_44
                                            value_41 = None
                                        value_45 = local_t2p_l1957_1d4b5b89c9_3.get()
                                        value_46 = local_t2p_l1960_1baf76544d_34
                                        value_47 = value_45 + value_46
                                        value_48 = value_47
                                        if math.isnan(value_48):
                                            value_48 = 0
                                        elif math.isinf(value_48):
                                            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                        else:
                                            value_48 = int(value_48)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = local_t2p_l1954_9e156839e7_0.get()
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        value_52 = local_t2p_l1955_a305959a88_1.get()
                                        value_53 = local_t2p_l1960_1baf76544d_34
                                        value_54 = value_52 + value_53
                                        value_55 = value_54
                                        if math.isnan(value_55):
                                            value_55 = 0
                                        elif math.isinf(value_55):
                                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                        else:
                                            value_55 = int(value_55)
                                        value_56 = int(value_55) & ((1 << 64) - 1)
                                        if value_56 < 0 or value_56 >= len(value_51.cells):
                                            raise PortableFault(1, None)
                                        value_57 = value_51.cells[value_56].get()
                                        if value_40 is not None:
                                            raise value_40
                                        if value_49 < 0 or value_49 >= len(value_41.cells):
                                            raise PortableFault(1, None)
                                        value_41.cells[value_49].value = value_57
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
                                        value_58 = local_t2p_l1960_1baf76544d_34
                                        value_59 = value_58 + 1.0
                                        local_t2p_l1960_1baf76544d_34 = value_59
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b = False
def fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b(state, local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1):
    "Generated function: fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b"
    global _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2315_96e6fca18b = True
    with state._heap.frame(state, (local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2105_801448df85_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2105_801448df85_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 7
                if value_8:
                    try:
                        value_9 = local_t2p_l2105_801448df85_0.get()
                        _roots.operands[0].append(value_9)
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
                value_10 = _Cell("t2p: Object.prototype.valueOf primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03 = False
def fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03(state, local_t2p_l2211_88f19e068a_0, local_t2p_l2212_cbd54913f3_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03"
    global _linked_fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectDefine_244472____912e868f03 = True
    with state._heap.frame(state, (local_t2p_l2211_88f19e068a_0, local_t2p_l2212_cbd54913f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2212_cbd54913f3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2213_3f617efb4d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2213_3f617efb4d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2213_3f617efb4d_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.defineProperty called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l2212_cbd54913f3_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2214_f5d40c78d1_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2214_f5d40c78d1_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2213_3f617efb4d_6
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2214_f5d40c78d1_18
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2212_cbd54913f3_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_normalizedDescriptor_2368_56ebfbcdad(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_internalDefine_240441____18800007b4(state, value_21, value_23, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_proxySet_248233____3919b29896 = False
def fn_t2p_rt_core_ts_proxySet_248233____3919b29896(state, local_t2p_l2246_14a87b5388_0, local_t2p_l2247_5465214602_1, local_t2p_l2248_74cce6a289_2, local_t2p_l2249_a7ee77522f_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySet_248233____3919b29896"
    global _linked_fn_t2p_rt_core_ts_proxySet_248233____3919b29896, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxySet_248233____3919b29896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxySet_248233____3919b29896 = True
    with state._heap.frame(state, (local_t2p_l2246_14a87b5388_0, local_t2p_l2247_5465214602_1, local_t2p_l2248_74cce6a289_2, local_t2p_l2249_a7ee77522f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2246_14a87b5388_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2247_5465214602_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2248_74cce6a289_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2249_a7ee77522f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1(state, value_6, value_8, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca = False
def fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca(state, local_t2p_l2362_8e80d3f276_0):
    "Generated function: fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca"
    global _linked_fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca, unit_73e301235121, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyPrototype_259096____7825d57dca = True
    with state._heap.frame(state, (local_t2p_l2362_8e80d3f276_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2362_8e80d3f276_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2363_50fd08e87d_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2363_50fd08e87d_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l2363_50fd08e87d_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l2364_b0aa43fb22_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2364_b0aa43fb22_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2363_50fd08e87d_5
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                local_t2p_l2365_28709fb8c6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2365_28709fb8c6_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2365_28709fb8c6_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2366_fa80a698da_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2366_fa80a698da_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2366_fa80a698da_18
                value_21 = value_20.tag
                value_22 = value_21 == 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_23)
                        state._heap.poll()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l2364_b0aa43fb22_9
                                value_26 = _Cell(value_25)
                                value_27 = _Vector([value_26], 1)
                                local_t2p_l2367_4ccd34bbf2_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l2367_4ccd34bbf2_27)
                            value_30 = value_29
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, value_24, value_31)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2366_fa80a698da_18
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l2365_28709fb8c6_13
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l2364_b0aa43fb22_9
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l2368_391cf6e2d5_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l2368_391cf6e2d5_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_34, value_36, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l2369_25b630f2fa_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2369_25b630f2fa_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2369_25b630f2fa_44
                value_47 = value_46.tag
                value_48 = value_47 != 7
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l2369_25b630f2fa_44
                    value_51 = value_50.tag
                    value_52 = value_51 != 1
                    value_49 = value_52
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("'getPrototypeOf' on proxy: trap returned neither object nor null")
                        _stmt_stack[-1].append(value_53)
                        value_54 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_53)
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
                value_55 = local_t2p_l2364_b0aa43fb22_9
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_56)
                value_58 = not (value_57)
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l2369_25b630f2fa_44
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_62)
                    state._heap.poll()
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        try:
                            value_64 = local_t2p_l2364_b0aa43fb22_9
                            value_65 = _Cell(value_64)
                            value_66 = _Vector([value_65], 1)
                            local_t2p_l2370_461196f39a_66 = _roots.bind(_Cell(value_66))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l2370_461196f39a_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, value_63, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_61, value_72)
                    value_74 = not (value_73)
                    value_59 = value_74
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_75 = _Cell("'getPrototypeOf' on proxy: proxy target is non-extensible but the trap did not return its actual prototype")
                        _stmt_stack[-1].append(value_75)
                        value_76 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_75)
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
            try:
                value_77 = local_t2p_l2369_25b630f2fa_44
                _roots.operands[0].append(value_77)
                return value_77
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

def fn_t2p_rt_core_ts_proxyCallWithoutNew_26289_8d35c18bc9(state, local_t2p_l2402_533fd0da7e_0, local_t2p_l2403_13502bb314_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCallWithoutNew_26289_8d35c18bc9"
    with state._heap.frame(state, (local_t2p_l2402_533fd0da7e_0, local_t2p_l2403_13502bb314_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Proxy requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271195____b278295976 = False
def fn_t2p_rt_core_ts_t2p_top_271195____b278295976(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271195____b278295976"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271195____b278295976, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271195____b278295976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271195____b278295976 = True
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
                value_3 = _Cell("unshift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayUnshift_208872____7c46876e7c), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e = False
def fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272784____cc41c6581e = True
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
                value_3 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringLastIndexOf_166650__7599d26a5a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringLastIndexOf_166650__7599d26a5a, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringLastIndexOf_166650__7599d26a5a), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f = False
def fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f = True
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
                value_3 = _Cell("endsWith")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringEndsWith_167700____ec571464e8), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0 = False
def fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0 = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringConcat_172075____ef35584184(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringConcat_172075____ef35584184, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringConcat_172075____ef35584184), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6 = False
def fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273713____6c7dc874b6 = True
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
                value_3 = _Cell("replaceAll")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringReplaceAll_176765___8cb0f37438(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringReplaceAll_176765___8cb0f37438, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringReplaceAll_176765___8cb0f37438), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58 = False
def fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273982____a4fcf26e58 = True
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
                value_3 = _Cell("normalize")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringNormalize_181127____eecb8fa77f), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274218____9064164740 = False
def fn_t2p_rt_core_ts_t2p_top_274218____9064164740(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274218____9064164740"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274218____9064164740, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274218____9064164740:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274218____9064164740 = True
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
                value_3 = _Cell("toLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringToLowerCase_190341__715de3136e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringToLowerCase_190341__715de3136e, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringToLowerCase_190341__715de3136e), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c = False
def fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_274348____fa5fc5409c = True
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
                value_3 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_0aaf0bedd4), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b = False
def fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_274959____104f15d80b = True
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
                value_3 = _Cell("message")
                _stmt_stack[-1].append(value_3)
                value_4 = ""
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_weakSet_294852____30daf163ca = False
def fn_t2p_rt_core_ts_weakSet_294852____30daf163ca(state, local_t2p_l2559_02f5992d46_0, local_t2p_l2560_5c25be2b10_1):
    "Generated function: fn_t2p_rt_core_ts_weakSet_294852____30daf163ca"
    global _linked_fn_t2p_rt_core_ts_weakSet_294852____30daf163ca, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_weakSet_294852____30daf163ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_weakSet_294852____30daf163ca = True
    with state._heap.frame(state, (local_t2p_l2559_02f5992d46_0, local_t2p_l2560_5c25be2b10_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2559_02f5992d46_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2560_5c25be2b10_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284 = False
def fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284(state, local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2, local_t2p_l2566_a0bd36453a_3):
    "Generated function: fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284"
    global _linked_fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284 = True
    with state._heap.frame(state, (local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2, local_t2p_l2566_a0bd36453a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2563_945700f8cb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2565_90f0dea003_2.get()
                if value_7:
                    value_8 = "WeakSet"
                else:
                    value_8 = "WeakMap"
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2566_a0bd36453a_3.get()
                if value_10:
                    value_11 = "delete"
                else:
                    value_11 = "has"
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2567_2b1d7feea3_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2567_2b1d7feea3_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2564_b16b5e73f4_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2568_45b3acf7d9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2568_45b3acf7d9_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2569_1d1a1e4247_19 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2568_45b3acf7d9_18
                value_22 = value_21.tag
                value_23 = value_22 == 7
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2566_a0bd36453a_3.get()
                        if value_24:
                            value_26 = local_t2p_l2567_2b1d7feea3_13
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l2568_45b3acf7d9_18
                            if value_29.tag != 7:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            _stmt_stack[-1].append(value_30)
                            if not isinstance(value_28, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
                            value_31 = id(value_30) in value_28.entries
                            if value_31:
                                del value_28.entries[id(value_30)]
                            value_25 = value_31
                        else:
                            value_32 = local_t2p_l2567_2b1d7feea3_13
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l2568_45b3acf7d9_18
                            if value_35.tag != 7:
                                raise PortableFault(1, None)
                            value_36 = value_35._read(0)
                            _stmt_stack[-1].append(value_36)
                            if not isinstance(value_34, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_34.check(state._heap, value_36, 1, "t2p: invalid weak-table handle")
                            value_37 = id(value_36) in value_34.entries
                            value_25 = value_37
                        local_t2p_l2569_1d1a1e4247_19 = value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_38 = local_t2p_l2568_45b3acf7d9_18
                value_39 = value_38.tag
                value_40 = value_39 == 6
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l2568_45b3acf7d9_18
                    if value_42.tag != 6:
                        raise PortableFault(1, None)
                    value_43 = value_42._read(0)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9(state, value_44)
                    value_41 = value_45
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2566_a0bd36453a_3.get()
                        if value_46:
                            value_48 = local_t2p_l2567_2b1d7feea3_13
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l2568_45b3acf7d9_18
                            if value_51.tag != 6:
                                raise PortableFault(1, None)
                            value_52 = value_51._read(0)
                            _stmt_stack[-1].append(value_52)
                            if not isinstance(value_50, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_50.check(state._heap, value_52, 1, "t2p: invalid weak-table handle")
                            value_53 = id(value_52) in value_50.entries
                            if value_53:
                                del value_50.entries[id(value_52)]
                            value_47 = value_53
                        else:
                            value_54 = local_t2p_l2567_2b1d7feea3_13
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l2568_45b3acf7d9_18
                            if value_57.tag != 6:
                                raise PortableFault(1, None)
                            value_58 = value_57._read(0)
                            _stmt_stack[-1].append(value_58)
                            if not isinstance(value_56, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_56.check(state._heap, value_58, 1, "t2p: invalid weak-table handle")
                            value_59 = id(value_58) in value_56.entries
                            value_47 = value_59
                        local_t2p_l2569_1d1a1e4247_19 = value_47
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_60 = local_t2p_l2569_1d1a1e4247_19
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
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

def fn_t2p_rt_core_ts_weakSetDelete_295963____cf296a668b(state, local_t2p_l2576_19fa634d29_0, local_t2p_l2577_5dbd7d6354_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetDelete_295963____cf296a668b"
    with state._heap.frame(state, (local_t2p_l2576_19fa634d29_0, local_t2p_l2577_5dbd7d6354_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2576_19fa634d29_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2577_5dbd7d6354_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284(state, value_4, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_mapData_302667____43eea8ce45 = False
def fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, local_t2p_l2635_bd99457d47_0, local_t2p_l2636_043cf7a3dc_1):
    "Generated function: fn_t2p_rt_core_ts_mapData_302667____43eea8ce45"
    global _linked_fn_t2p_rt_core_ts_mapData_302667____43eea8ce45, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_mapData_302667____43eea8ce45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_mapData_302667____43eea8ce45 = True
    with state._heap.frame(state, (local_t2p_l2635_bd99457d47_0, local_t2p_l2636_043cf7a3dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2635_bd99457d47_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2635_bd99457d47_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                            local_t2p_l2637_e1b25702c3_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2637_e1b25702c3_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2637_e1b25702c3_10
                            value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                            value_14 = value_13 == 17
                            if value_14:
                                try:
                                    value_15 = local_t2p_l2637_e1b25702c3_10
                                    if value_15.tag != 17:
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
                value_17 = local_t2p_l2636_043cf7a3dc_1.get()
                value_18 = value_17 + " called on incompatible receiver"
                value_19 = "Method Map.prototype." + value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_20)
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

_linked_fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423 = False
def fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423(state, local_t2p_l2891_dcab88f2e5_0):
    "Generated function: fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423"
    global _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423 = True
    with state._heap.frame(state, (local_t2p_l2891_dcab88f2e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2891_dcab88f2e5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 6
                if value_4:
                    value_6 = local_t2p_l2891_dcab88f2e5_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    if value_9:
                        value_11 = local_t2p_l2891_dcab88f2e5_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        value_10 = value_14
                    else:
                        value_10 = ""
                    value_15 = "Symbol(" + value_10
                    value_16 = value_15 + ")"
                    value_5 = value_16
                else:
                    value_17 = local_t2p_l2891_dcab88f2e5_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_18)
                    value_5 = value_19
                local_t2p_l2892_29ce2b5977_19 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2892_29ce2b5977_19
                value_22 = "Object prototype may only be an Object or null: " + value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c = False
def fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c(state, local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c"
    global _linked_fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c = True
    with state._heap.frame(state, (local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2899_da4f491e27_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2900_6ede755032_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2900_6ede755032_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2900_6ede755032_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Object.defineProperties called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l2900_6ede755032_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2899_da4f491e27_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7(state, value_14, value_19)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a = False
def fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, local_t2p_l3196_207b7dbd25_0, local_t2p_l3197_f2851362a1_1, local_t2p_l3198_29602ec731_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a"
    global _linked_fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a = True
    with state._heap.frame(state, (local_t2p_l3196_207b7dbd25_0, local_t2p_l3197_f2851362a1_1, local_t2p_l3198_29602ec731_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3196_207b7dbd25_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("number")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3199_0194c6e4d2_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3199_0194c6e4d2_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3197_f2851362a1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("number")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3200_6ee2bbf2f7_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3200_6ee2bbf2f7_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3201_5907389f62_13 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3202_703f550d76_14 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3199_0194c6e4d2_7
                value_17 = value_16.tag
                value_18 = value_17 == 4
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l3200_6ee2bbf2f7_12
                    value_21 = value_20.tag
                    value_22 = value_21 == 4
                    value_19 = value_22
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l3199_0194c6e4d2_7
                        if value_23.tag != 4:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3200_6ee2bbf2f7_12
                        if value_26.tag != 4:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790(state, value_25, value_28)
                        local_t2p_l3201_5907389f62_13.value = value_29
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l3202_703f550d76_14.value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3199_0194c6e4d2_7
                        value_31 = value_30.tag
                        value_32 = value_31 == 5
                        value_33 = value_32
                        if not value_32:
                            value_34 = local_t2p_l3199_0194c6e4d2_7
                            value_35 = value_34.tag
                            value_36 = value_35 == 4
                            value_33 = value_36
                        value_37 = value_33
                        if value_33:
                            value_38 = local_t2p_l3200_6ee2bbf2f7_12
                            value_39 = value_38.tag
                            value_40 = value_39 == 5
                            value_41 = value_40
                            if not value_40:
                                value_42 = local_t2p_l3200_6ee2bbf2f7_12
                                value_43 = value_42.tag
                                value_44 = value_43 == 4
                                value_41 = value_44
                            value_37 = value_41
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l3199_0194c6e4d2_7
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l3200_6ee2bbf2f7_12
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_compareUnits_396016____a2bfbbf074(state, value_48, value_52)
                                local_t2p_l3201_5907389f62_13.value = value_53
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l3202_703f550d76_14.value = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l3199_0194c6e4d2_7
                                value_55 = value_54.tag
                                value_56 = value_55 == 8
                                value_57 = value_56
                                if not value_56:
                                    value_58 = local_t2p_l3200_6ee2bbf2f7_12
                                    value_59 = value_58.tag
                                    value_60 = value_59 == 8
                                    value_57 = value_60
                                if value_57:
                                    with _roots.heap.statement_context:
                                        value_61 = local_t2p_l3199_0194c6e4d2_7
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l3200_6ee2bbf2f7_12
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCompareValues_14304_fdae9af5f3(state, value_62, value_64)
                                        local_t2p_l3201_5907389f62_13.value = value_65
                                    try:
                                        local_t2p_l3202_703f550d76_14.value = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l3199_0194c6e4d2_7
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_67)
                                        local_t2p_l3201_5907389f62_13.value = value_68
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l3200_6ee2bbf2f7_12
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_70)
                                        local_t2p_l3202_703f550d76_14.value = value_71
                            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l3198_29602ec731_2.get()
                value_73 = value_72 == "Lt"
                if value_73:
                    try:
                        value_74 = local_t2p_l3201_5907389f62_13.get()
                        value_75 = local_t2p_l3202_703f550d76_14.get()
                        value_76 = value_74 < value_75
                        return value_76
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
                value_77 = local_t2p_l3198_29602ec731_2.get()
                value_78 = value_77 == "Le"
                if value_78:
                    try:
                        value_79 = local_t2p_l3201_5907389f62_13.get()
                        value_80 = local_t2p_l3202_703f550d76_14.get()
                        value_81 = value_79 <= value_80
                        return value_81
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
                value_82 = local_t2p_l3198_29602ec731_2.get()
                value_83 = value_82 == "Gt"
                if value_83:
                    try:
                        value_84 = local_t2p_l3201_5907389f62_13.get()
                        value_85 = local_t2p_l3202_703f550d76_14.get()
                        value_86 = value_84 > value_85
                        return value_86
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
                value_87 = local_t2p_l3198_29602ec731_2.get()
                value_88 = value_87 == "Ge"
                if value_88:
                    try:
                        value_89 = local_t2p_l3201_5907389f62_13.get()
                        value_90 = local_t2p_l3202_703f550d76_14.get()
                        value_91 = value_89 >= value_90
                        return value_91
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
                value_92 = _Cell("t2p: unknown source relational operation")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_92)
                _stmt_stack[-1].append(value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_mathSign_376228____fc8467d368 = False
def fn_t2p_rt_core_ts_mathSign_376228____fc8467d368(state, local_t2p_l3287_9701f60321_0, local_t2p_l3288_8952e1f7b5_1):
    "Generated function: fn_t2p_rt_core_ts_mathSign_376228____fc8467d368"
    global _linked_fn_t2p_rt_core_ts_mathSign_376228____fc8467d368, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathSign_376228____fc8467d368:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathSign_376228____fc8467d368 = True
    with state._heap.frame(state, (local_t2p_l3287_9701f60321_0, local_t2p_l3288_8952e1f7b5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3288_8952e1f7b5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                local_t2p_l3289_9e43a8427a_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3289_9e43a8427a_6
                value_9 = value_8 > 0.0
                if value_9:
                    try:
                        value_10 = 1.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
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
                value_12 = local_t2p_l3289_9e43a8427a_6
                value_13 = value_12 < 0.0
                if value_13:
                    try:
                        value_14 = -(1.0)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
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
            try:
                value_17 = local_t2p_l3289_9e43a8427a_6
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18 = False
def fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18(state, local_t2p_l3386_3f66ed46ab_0, local_t2p_l3387_ae16cd964f_1):
    "Generated function: fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18"
    global _linked_fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18, unit_3c889f07539d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18:
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathRandom_383386____0ea4546b18 = True
    with state._heap.frame(state, (local_t2p_l3386_3f66ed46ab_0, local_t2p_l3387_ae16cd964f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state)
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65 = False
def fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65(state, local_t2p_l3415_db84b79d22_0, local_t2p_l3416_442bdf858d_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65"
    global _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65 = True
    with state._heap.frame(state, (local_t2p_l3415_db84b79d22_0, local_t2p_l3416_442bdf858d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3416_442bdf858d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3417_de4d0dd0af_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3417_de4d0dd0af_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3417_de4d0dd0af_6
                value_9 = value_8.tag
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3417_de4d0dd0af_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l3417_de4d0dd0af_6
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
                if value_16:
                    value_22 = local_t2p_l3417_de4d0dd0af_6
                    if value_22.tag != 3:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_24 = value_23 <= 9007199254740991.0
                    value_21 = value_24
                value_25 = value_21
                if value_21:
                    value_26 = local_t2p_l3417_de4d0dd0af_6
                    if value_26.tag != 3:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = -(9007199254740991.0)
                    value_29 = value_27 >= value_28
                    value_25 = value_29
                value_30 = value_25
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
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

_linked_fn_t2p_rt_core_ts_jsDelete_393073____9158918507 = False
def fn_t2p_rt_core_ts_jsDelete_393073____9158918507(state, local_t2p_l3443_b18d8a1614_0, local_t2p_l3444_f1d2d15340_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDelete_393073____9158918507"
    global _linked_fn_t2p_rt_core_ts_jsDelete_393073____9158918507, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsDelete_393073____9158918507:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsDelete_393073____9158918507 = True
    with state._heap.frame(state, (local_t2p_l3443_b18d8a1614_0, local_t2p_l3444_f1d2d15340_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3443_b18d8a1614_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3444_f1d2d15340_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDeleteMode_393183____c879ff38f6(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e = False
def fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e(state, local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e"
    global _linked_fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e = True
    with state._heap.frame(state, (local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3518_28d777ea8c_0.get()
                value_4 = value_3 == 8490.0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3519_dbdc835dd2_1.get()
                        if value_5:
                            value_7 = local_t2p_l3518_28d777ea8c_0.get()
                            value_6 = value_7
                        else:
                            value_6 = 107.0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3519_dbdc835dd2_1.get()
                if value_8:
                    value_10 = local_t2p_l3518_28d777ea8c_0.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_upperOf_183689____00364d481f(state, value_11)
                    value_9 = value_12
                else:
                    value_13 = local_t2p_l3518_28d777ea8c_0.get()
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_lowerOf_185186____955409cee0(state, value_14)
                    value_9 = value_15
                local_t2p_l3520_c02420ab6d_15 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3520_c02420ab6d_15
                value_18 = value_17 < 0.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l3518_28d777ea8c_0.get()
                                local_t2p_l3521_fb1c2e12e7_19 = value_19
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = local_t2p_l3521_fb1c2e12e7_19
                            value_22 = value_21 == 0.0
                            if value_22:
                                value_23 = "0"
                            else:
                                value_24 = local_t2p_l3521_fb1c2e12e7_19
                                value_25 = _roots.keep(_t2p_float_text(value_24, 64, "Decimal"))
                                value_23 = value_25
                            value_26 = _roots.keep(value_23)
                        value_27 = value_26 + " is not translated yet"
                        value_28 = "t2p: regular expression case mapping of U+" + value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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
                    try:
                        value_31 = local_t2p_l3518_28d777ea8c_0.get()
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
            try:
                value_32 = local_t2p_l3520_c02420ab6d_15
                return value_32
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

_linked_fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12 = False
def fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12(state, local_t2p_l3525_593b4fd010_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12"
    global _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_402538_3013b98b12 = True
    with state._heap.frame(state, (local_t2p_l3525_593b4fd010_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l3525_593b4fd010_0.get()
                state.global_t2p_rt_core_ts_realmExit_401549____491f073863.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                state.global_t2p_rt_core_ts_realmExitInstalled_401586_1d0271e149.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53 = False
def fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53"
    global _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.get()
                if value_1:
                    _stmt_stack.append([])
                    try:
                        value_2 = state.global_t2p_rt_core_ts_realmHostRelease_401693___6c0ebb75db.get()
                        _stmt_stack[-1].append(value_2)
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.invoke()
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04 = False
def fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04(state, local_t2p_l3542_fcfa1af462_0, local_t2p_l3543_ede67e72dd_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04 = True
    with state._heap.frame(state, (local_t2p_l3542_fcfa1af462_0, local_t2p_l3543_ede67e72dd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3543_ede67e72dd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3544_2be246cb3f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3544_2be246cb3f_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l3542_fcfa1af462_0.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.invoke()
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_8:
                        raise
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            try:
                                value_11 = local_t2p_l3544_2be246cb3f_5
                                state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_11
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382 = False
def fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382(state):
    "Generated function: fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382"
    global _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__e737ff6382 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5 = False
def fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_0d489478a5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79 = False
def fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79(state):
    "Generated function: fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79"
    global _linked_fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintPrototype_138411____0af415eb79 = True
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
                value_7 = fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187 = False
def fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187(state):
    "Generated function: fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187"
    global _linked_fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_regExpHooks_162979___init_02d6906187 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_1()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_5()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_7()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_9()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_10 = _roots.keep(value_9())
                        def value_11():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_11()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_regExpUnlinked_162841____29ebed0ac9), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_162714____ad1469aedc(value_2, value_4, value_6, value_8, value_10, value_12))
                        local_t2p_l16_0ee134e0ea_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l16_0ee134e0ea_13)
                    value_16 = value_15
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820 = False
def fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_271150_done___ini_3aade2b820 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271150____f3e132bf96(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126 = False
def fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_271338_done___ini_977616c126 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271338____23b7542c13(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c = False
def fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_272020_done___ini_730095db8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_272020____c7b162c665(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955 = False
def fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_272065_done___ini_8df922b955 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_272065____f982291de3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c = False
def fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_273157_done___ini_f2ff6ef31c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4 = False
def fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274575_done___ini_3408f58cc4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274575____e0edc9472e(state)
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

_linked_fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a = False
def fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a(state):
    "Generated function: fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a"
    global _linked_fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefClassCache_292555__abae340e4a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab = False
def fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_405530_done___ini_7e8475d9ab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022(state)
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
