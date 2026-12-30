# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d = False
def fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, local_t2p_l813_c80be2be52_0, local_t2p_l814_96e50a172b_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d"
    global _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d, unit_4d89f1d7a209, unit_978244ecfe9e, unit_aa270f37c9f7, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d = True
    with state._heap.frame(state, (local_t2p_l813_c80be2be52_0, local_t2p_l814_96e50a172b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l814_96e50a172b_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_aa270f37c9f7.fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l815_2b5c5f8886_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l815_2b5c5f8886_5.get()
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
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_15 = local_t2p_l813_c80be2be52_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                local_t2p_l816_7a38bb7514_17 = _roots.bind(_Cell(value_17))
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
                        local_t2p_l817_3c945fe32a_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l817_3c945fe32a_19)
                    value_22 = value_21
                local_t2p_l818_9c61db4393_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l819_ac1b72ef0e_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l819_ac1b72ef0e_23
                            value_26 = local_t2p_l815_2b5c5f8886_5.get()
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
                                    value_33 = local_t2p_l815_2b5c5f8886_5.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = local_t2p_l819_ac1b72ef0e_23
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
                                    local_t2p_l820_155c17c366_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l820_155c17c366_38.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                    if value_42:
                                        value_44 = local_t2p_l820_155c17c366_38.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_43 = value_48
                                    else:
                                        value_49 = local_t2p_l820_155c17c366_38.get()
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
                                    local_t2p_l821_1fd1a58e33_53 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                    local_t2p_l822_2e65f76d5d_55 = value_55
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l823_f61a35aebc_56 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_58 = local_t2p_l823_f61a35aebc_56
                                                value_59 = local_t2p_l816_7a38bb7514_17.get()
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
                                                    nonlocal local_t2p_l819_ac1b72ef0e_23, local_t2p_l822_2e65f76d5d_55, local_t2p_l823_f61a35aebc_56
                                                    with _roots.heap.statement_context:
                                                        value_67 = local_t2p_l816_7a38bb7514_17.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l823_f61a35aebc_56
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
                                                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l821_1fd1a58e33_53.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_76, value_79)
                                                        if value_80:
                                                            try:
                                                                value_81 = local_t2p_l823_f61a35aebc_56
                                                                local_t2p_l822_2e65f76d5d_55 = value_81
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
                                                def value_82():
                                                    nonlocal local_t2p_l819_ac1b72ef0e_23, local_t2p_l822_2e65f76d5d_55, local_t2p_l823_f61a35aebc_56
                                                    try:
                                                        value_83 = local_t2p_l823_f61a35aebc_56
                                                        value_84 = value_83 + 1.0
                                                        local_t2p_l823_f61a35aebc_56 = value_84
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_82()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_85 = local_t2p_l822_2e65f76d5d_55
                                    value_86 = value_85 >= 0.0
                                    if value_86:
                                        def value_87():
                                            nonlocal local_t2p_l819_ac1b72ef0e_23, local_t2p_l822_2e65f76d5d_55
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_88 = local_t2p_l816_7a38bb7514_17.get()
                                                    if value_88 is None:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88.get()
                                                    value_90 = local_t2p_l822_2e65f76d5d_55
                                                    value_91 = value_90
                                                    if math.isnan(value_91):
                                                        value_91 = 0
                                                    elif math.isinf(value_91):
                                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                    else:
                                                        value_91 = int(value_91)
                                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                                    if value_92 < 0 or value_92 >= len(value_89.cells):
                                                        raise PortableFault(1, None)
                                                    value_93 = value_89.cells[value_92].get()
                                                    local_t2p_l824_24222d541b_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l824_24222d541b_93)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_95 = local_t2p_l824_24222d541b_93
                                                    if value_95 is None:
                                                        raise PortableFault(1, None)
                                                    value_96 = value_95.get()
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = (value_96._fields[4].get() if value_96._addressed & (1 << 4) else value_96._fields[4])
                                                    value_98 = local_t2p_l820_155c17c366_38.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    if value_98 is None:
                                                        raise PortableFault(1, None)
                                                    value_99 = value_98.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = (value_99._fields[5].get() if value_99._addressed & (1 << 5) else value_99._fields[5])
                                                    value_101 = value_97 != value_100
                                                    if value_101:
                                                        with _roots.heap.statement_context:
                                                            value_102 = _Cell("t2p: native property kind differs from its implementation")
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_104 = local_t2p_l824_24222d541b_93
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _storage._copy_722c8d56560652(value_106, False)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = local_t2p_l820_155c17c366_38.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    if value_109 is None:
                                                        raise PortableFault(1, None)
                                                    value_110 = value_109.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = local_t2p_l820_155c17c366_38.get()
                                                    _stmt_stack[-1].append(value_113)
                                                    if value_113 is None:
                                                        raise PortableFault(1, None)
                                                    value_114 = value_113.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = (value_114._fields[9].get() if value_114._addressed & (1 << 9) else value_114._fields[9])
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, value_108, value_112, value_116)
                                                with _roots.heap.statement_context:
                                                    value_118 = local_t2p_l818_9c61db4393_22.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    if value_118 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_118.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_120 = local_t2p_l821_1fd1a58e33_53.get()
                                                            value_121 = _storage._copy_722c8d56560652(value_120, False)
                                                            value_122 = local_t2p_l824_24222d541b_93
                                                            if value_122 is None:
                                                                raise PortableFault(1, None)
                                                            value_123 = value_122.get()
                                                            value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                                                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                            value_126 = local_t2p_l824_24222d541b_93
                                                            if value_126 is None:
                                                                raise PortableFault(1, None)
                                                            value_127 = value_126.get()
                                                            value_128 = (value_127._fields[2].get() if value_127._addressed & (1 << 2) else value_127._fields[2])
                                                            value_129 = _storage._copy_722c8d56560652(value_128, False)
                                                            value_130 = local_t2p_l824_24222d541b_93
                                                            if value_130 is None:
                                                                raise PortableFault(1, None)
                                                            value_131 = value_130.get()
                                                            value_132 = (value_131._fields[3].get() if value_131._addressed & (1 << 3) else value_131._fields[3])
                                                            value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                            value_134 = local_t2p_l824_24222d541b_93
                                                            if value_134 is None:
                                                                raise PortableFault(1, None)
                                                            value_135 = value_134.get()
                                                            value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                                            value_137 = local_t2p_l820_155c17c366_38.get()
                                                            if value_137 is None:
                                                                raise PortableFault(1, None)
                                                            value_138 = value_137.get()
                                                            value_139 = (value_138._fields[2].get() if value_138._addressed & (1 << 2) else value_138._fields[2])
                                                            value_140 = local_t2p_l820_155c17c366_38.get()
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            value_142 = (value_141._fields[4].get() if value_141._addressed & (1 << 4) else value_141._fields[4])
                                                            value_143 = local_t2p_l820_155c17c366_38.get()
                                                            if value_143 is None:
                                                                raise PortableFault(1, None)
                                                            value_144 = value_143.get()
                                                            value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                                                            value_146 = local_t2p_l824_24222d541b_93
                                                            if value_146 is None:
                                                                raise PortableFault(1, None)
                                                            value_147 = value_146.get()
                                                            value_148 = (value_147._fields[8].get() if value_147._addressed & (1 << 8) else value_147._fields[8])
                                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_121, value_125, value_129, value_133, value_136, value_139, value_142, value_145, value_148)
                                                            local_t2p_l825_ee2860b1a6_149 = _roots.bind(_Cell(value_149))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_151 = _roots.keep(local_t2p_l825_ee2860b1a6_149)
                                                        value_152 = value_151
                                                    value_153 = value_119.capacity
                                                    try:
                                                        value_119.cells.append(_Cell(value_152))
                                                        value_154 = len(value_119.cells)
                                                        value_119.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
                                                        if value_119.capacity != value_153:
                                                            value_119.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                        value_87()
                                    else:
                                        def value_155():
                                            nonlocal local_t2p_l819_ac1b72ef0e_23, local_t2p_l822_2e65f76d5d_55
                                            with _roots.heap.statement_context:
                                                value_156 = local_t2p_l818_9c61db4393_22.get()
                                                _stmt_stack[-1].append(value_156)
                                                if value_156 is None:
                                                    raise PortableFault(1, None)
                                                value_157 = value_156.get()
                                                _stmt_stack[-1].append(value_157)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_158 = local_t2p_l821_1fd1a58e33_53.get()
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        if value_160 is None:
                                                            raise PortableFault(1, None)
                                                        value_161 = value_160.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = (value_161._fields[7].get() if value_161._addressed & (1 << 7) else value_161._fields[7])
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _storage._copy_722c8d56560652(value_162, False)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_164)
                                                        state._heap.poll()
                                                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_165)
                                                        state._heap.poll()
                                                        value_166 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_166)
                                                        if value_166 is None:
                                                            raise PortableFault(1, None)
                                                        value_167 = value_166.get()
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = (value_167._fields[5].get() if value_167._addressed & (1 << 5) else value_167._fields[5])
                                                        value_169 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        if value_169 is None:
                                                            raise PortableFault(1, None)
                                                        value_170 = value_169.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = (value_170._fields[2].get() if value_170._addressed & (1 << 2) else value_170._fields[2])
                                                        value_172 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_172)
                                                        if value_172 is None:
                                                            raise PortableFault(1, None)
                                                        value_173 = value_172.get()
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = (value_173._fields[4].get() if value_173._addressed & (1 << 4) else value_173._fields[4])
                                                        value_175 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_175)
                                                        if value_175 is None:
                                                            raise PortableFault(1, None)
                                                        value_176 = value_175.get()
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = (value_176._fields[3].get() if value_176._addressed & (1 << 3) else value_176._fields[3])
                                                        value_178 = local_t2p_l820_155c17c366_38.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        if value_178 is None:
                                                            raise PortableFault(1, None)
                                                        value_179 = value_178.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = (value_179._fields[6].get() if value_179._addressed & (1 << 6) else value_179._fields[6])
                                                        if value_180:
                                                            value_181 = ""
                                                        else:
                                                            value_182 = local_t2p_l814_96e50a172b_1.get()
                                                            value_183 = value_182 + "."
                                                            value_184 = local_t2p_l820_155c17c366_38.get()
                                                            _stmt_stack[-1].append(value_184)
                                                            if value_184 is None:
                                                                raise PortableFault(1, None)
                                                            value_185 = value_184.get()
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                                                            value_187 = value_183 + value_186
                                                            value_181 = value_187
                                                        value_188 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_159, value_163, value_164, value_165, value_168, value_171, value_174, value_177, value_181))
                                                        local_t2p_l826_eb84f48600_188 = _roots.bind(_Cell(value_188))
                                                    value_190 = _roots.keep(local_t2p_l826_eb84f48600_188)
                                                    value_191 = value_190
                                                value_192 = value_157.capacity
                                                try:
                                                    value_157.cells.append(_Cell(value_191))
                                                    value_193 = len(value_157.cells)
                                                    value_157.capacity = value_192 if value_193 <= value_192 else max(value_193, max(1, value_192 * 2))
                                                    if value_157.capacity != value_192:
                                                        value_157.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_155()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_194 = local_t2p_l819_ac1b72ef0e_23
                                value_195 = value_194 + 1.0
                                local_t2p_l819_ac1b72ef0e_23 = value_195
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
                    local_t2p_l827_cb9fe9de61_195 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_197 = local_t2p_l827_cb9fe9de61_195
                            value_198 = local_t2p_l816_7a38bb7514_17.get()
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            value_200 = len(value_199.cells)
                            value_201 = int(value_200) & ((1 << 64) - 1)
                            value_202 = float(value_201)
                            value_203 = value_197 < value_202
                            value_204 = value_203
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_204:
                            break
                        try:
                            try:
                                local_t2p_l828_23cbb029ff_204 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l829_99e41982d7_205 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_207 = local_t2p_l829_99e41982d7_205
                                            value_208 = local_t2p_l815_2b5c5f8886_5.get()
                                            if value_208 is None:
                                                raise PortableFault(1, None)
                                            value_209 = value_208.get()
                                            value_210 = len(value_209.cells)
                                            value_211 = int(value_210) & ((1 << 64) - 1)
                                            value_212 = float(value_211)
                                            value_213 = value_207 < value_212
                                            value_214 = value_213
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_214:
                                            break
                                        try:
                                            def value_215():
                                                nonlocal local_t2p_l827_cb9fe9de61_195, local_t2p_l828_23cbb029ff_204, local_t2p_l829_99e41982d7_205
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_216 = local_t2p_l815_2b5c5f8886_5.get()
                                                        if value_216 is None:
                                                            raise PortableFault(1, None)
                                                        value_217 = value_216.get()
                                                        value_218 = local_t2p_l829_99e41982d7_205
                                                        value_219 = value_218
                                                        if math.isnan(value_219):
                                                            value_219 = 0
                                                        elif math.isinf(value_219):
                                                            value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                                                        else:
                                                            value_219 = int(value_219)
                                                        value_220 = int(value_219) & ((1 << 64) - 1)
                                                        if value_220 < 0 or value_220 >= len(value_217.cells):
                                                            raise PortableFault(1, None)
                                                        value_221 = value_217.cells[value_220].get()
                                                        local_t2p_l830_503ec3ddf1_221 = value_221
                                                        _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_221)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_223 = local_t2p_l830_503ec3ddf1_221
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                                        if value_225:
                                                            value_227 = local_t2p_l830_503ec3ddf1_221
                                                            if value_227 is None:
                                                                raise PortableFault(1, None)
                                                            value_228 = value_227.get()
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = (value_228._fields[0].get() if value_228._addressed & (1 << 0) else value_228._fields[0])
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_226 = value_231
                                                        else:
                                                            value_232 = local_t2p_l830_503ec3ddf1_221
                                                            if value_232 is None:
                                                                raise PortableFault(1, None)
                                                            value_233 = value_232.get()
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
                                                            value_235 = value_234
                                                            value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                                                            _stmt_stack[-1].append(value_236)
                                                            state._heap.poll()
                                                            value_226 = value_236
                                                        local_t2p_l831_ccd751c3fb_236 = value_226
                                                        _roots.scopes[-1].append(local_t2p_l831_ccd751c3fb_236)
                                                    with _roots.heap.statement_context:
                                                        value_238 = local_t2p_l816_7a38bb7514_17.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        if value_238 is None:
                                                            raise PortableFault(1, None)
                                                        value_239 = value_238.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = local_t2p_l827_cb9fe9de61_195
                                                        value_241 = value_240
                                                        if math.isnan(value_241):
                                                            value_241 = 0
                                                        elif math.isinf(value_241):
                                                            value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                                        else:
                                                            value_241 = int(value_241)
                                                        value_242 = int(value_241) & ((1 << 64) - 1)
                                                        if value_242 < 0 or value_242 >= len(value_239.cells):
                                                            raise PortableFault(1, None)
                                                        value_243 = value_239.cells[value_242].get()
                                                        _stmt_stack[-1].append(value_243)
                                                        if value_243 is None:
                                                            raise PortableFault(1, None)
                                                        value_244 = value_243.get()
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = (value_244._fields[0].get() if value_244._addressed & (1 << 0) else value_244._fields[0])
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = _storage._copy_722c8d56560652(value_245, False)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = local_t2p_l831_ccd751c3fb_236
                                                        value_249 = _storage._copy_722c8d56560652(value_248, False)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_247, value_250)
                                                        if value_251:
                                                            try:
                                                                local_t2p_l828_23cbb029ff_204 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            pass
                                            value_215()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_252():
                                                nonlocal local_t2p_l827_cb9fe9de61_195, local_t2p_l828_23cbb029ff_204, local_t2p_l829_99e41982d7_205
                                                try:
                                                    value_253 = local_t2p_l829_99e41982d7_205
                                                    value_254 = value_253 + 1.0
                                                    local_t2p_l829_99e41982d7_205 = value_254
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_252()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_255 = local_t2p_l828_23cbb029ff_204
                                value_256 = not (value_255)
                                if value_256:
                                    _stmt_stack.append([])
                                    try:
                                        value_257 = local_t2p_l818_9c61db4393_22.get()
                                        _stmt_stack[-1].append(value_257)
                                        if value_257 is None:
                                            raise PortableFault(1, None)
                                        value_258 = value_257.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = local_t2p_l816_7a38bb7514_17.get()
                                        _stmt_stack[-1].append(value_259)
                                        if value_259 is None:
                                            raise PortableFault(1, None)
                                        value_260 = value_259.get()
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = local_t2p_l827_cb9fe9de61_195
                                        value_262 = value_261
                                        if math.isnan(value_262):
                                            value_262 = 0
                                        elif math.isinf(value_262):
                                            value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                        else:
                                            value_262 = int(value_262)
                                        value_263 = int(value_262) & ((1 << 64) - 1)
                                        if value_263 < 0 or value_263 >= len(value_260.cells):
                                            raise PortableFault(1, None)
                                        value_264 = value_260.cells[value_263].get()
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = value_258.capacity
                                        try:
                                            value_258.cells.append(_Cell(value_264))
                                            value_266 = len(value_258.cells)
                                            value_258.capacity = value_265 if value_266 <= value_265 else max(value_266, max(1, value_265 * 2))
                                            if value_258.capacity != value_265:
                                                value_258.owner = object()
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
                                value_267 = local_t2p_l827_cb9fe9de61_195
                                value_268 = value_267 + 1.0
                                local_t2p_l827_cb9fe9de61_195 = value_268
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
                value_269 = local_t2p_l813_c80be2be52_0.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l818_9c61db4393_22.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_270, value_272)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c = False
def fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c(state, local_t2p_l855_9448e4b991_0):
    "Generated function: fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c"
    global _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c = True
    with state._heap.frame(state, (local_t2p_l855_9448e4b991_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l855_9448e4b991_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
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

_linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151 = False
def fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1, local_t2p_l901_5009d65922_2):
    "Generated function: fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151"
    global _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151 = True
    with state._heap.frame(state, (local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1, local_t2p_l901_5009d65922_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l899_4fde799f57_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l900_89fe1ccc52_1.get()
                value_8 = value_7
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l902_a41dcfb6d4_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l902_a41dcfb6d4_9)
                    value_12 = value_11
                value_13 = value_12
                _stmt_stack[-1].append(value_13)
                value_14 = False
                value_15 = True
                value_16 = local_t2p_l901_5009d65922_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l903_d57d2019b6_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l903_d57d2019b6_18)
                    value_21 = value_20
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (value_8, value_13, value_14, value_15, value_17, value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71 = False
def fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, local_t2p_l1048_766e164b27_0, local_t2p_l1049_1a0bc7ea77_1, local_t2p_l1050_c6e972a369_2, local_t2p_l1051_c275c7fbfe_3, local_t2p_l1052_78b45c0cec_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71"
    global _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71 = True
    with state._heap.frame(state, (local_t2p_l1048_766e164b27_0, local_t2p_l1049_1a0bc7ea77_1, local_t2p_l1050_c6e972a369_2, local_t2p_l1051_c275c7fbfe_3, local_t2p_l1052_78b45c0cec_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1048_766e164b27_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 7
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
                value_9 = local_t2p_l1048_766e164b27_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1049_1a0bc7ea77_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1050_c6e972a369_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1051_c275c7fbfe_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1052_78b45c0cec_4.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_11, value_13, value_16, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382 = False
def fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, local_t2p_l1076_f52cbb6b74_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382"
    global _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382 = True
    with state._heap.frame(state, (local_t2p_l1076_f52cbb6b74_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1076_f52cbb6b74_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1076_f52cbb6b74_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_7)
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
            try:
                value_9 = local_t2p_l1076_f52cbb6b74_0.get()
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._copy_bd2038ed2e069f(value_12, False)
                local_t2p_l1077_62f6da52b6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1077_62f6da52b6_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1077_62f6da52b6_13
                value_16 = _storage._read_tag_bd2038ed2e069f(value_15, _roots.operands[-1])
                value_17 = value_16 == 1
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1076_f52cbb6b74_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("diagnostic")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_26)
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
                value_28 = local_t2p_l1077_62f6da52b6_13
                value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                value_30 = value_29 == 35
                if value_30:
                    try:
                        return "#<Window>"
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
                value_31 = local_t2p_l1077_62f6da52b6_13
                value_32 = _storage._read_tag_bd2038ed2e069f(value_31, _roots.operands[-1])
                value_33 = value_32 == 36
                if value_33:
                    try:
                        return "#<EventTarget>"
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
                value_34 = local_t2p_l1077_62f6da52b6_13
                value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                value_36 = value_35 == 3
                if value_36:
                    try:
                        return "[object Array]"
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
                value_37 = local_t2p_l1077_62f6da52b6_13
                value_38 = _storage._read_tag_bd2038ed2e069f(value_37, _roots.operands[-1])
                value_39 = value_38 == 30
                if value_39:
                    try:
                        return "[object Module]"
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
                value_40 = local_t2p_l1076_f52cbb6b74_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_42)
                if value_43:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l1076_f52cbb6b74_0.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                try:
                                    value_47 = _Vector([], 0)
                                    local_t2p_l1078_67d9741ce8_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l1078_67d9741ce8_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, value_46, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l1079_9cc8432b89_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l1079_9cc8432b89_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l1079_9cc8432b89_52
                            value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                            value_56 = value_55 == 4
                            value_57 = value_56
                            if value_56:
                                value_58 = local_t2p_l1079_9cc8432b89_52
                                if value_58.tag != 4:
                                    raise PortableFault(1, None)
                                value_59 = value_58._read(0)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_60)
                                value_62 = value_61 <= 100.0
                                value_57 = value_62
                            if value_57:
                                try:
                                    value_63 = local_t2p_l1079_9cc8432b89_52
                                    if value_63.tag != 4:
                                        raise PortableFault(1, None)
                                    value_64 = value_63._read(0)
                                    return value_64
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
                            value_65 = _Cell("t2p: callable property diagnostics need the native long-source rendering profile")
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
            with _roots.heap.statement_context:
                value_67 = local_t2p_l1077_62f6da52b6_13
                value_68 = _storage._read_tag_bd2038ed2e069f(value_67, _roots.operands[-1])
                value_69 = value_68 == 0
                value_70 = value_69
                if not value_69:
                    value_71 = local_t2p_l1077_62f6da52b6_13
                    value_72 = _storage._read_tag_bd2038ed2e069f(value_71, _roots.operands[-1])
                    value_73 = value_72 == 31
                    value_70 = value_73
                value_74 = value_70
                if not value_70:
                    value_75 = local_t2p_l1077_62f6da52b6_13
                    value_76 = _storage._read_tag_bd2038ed2e069f(value_75, _roots.operands[-1])
                    value_77 = value_76 == 14
                    value_74 = value_77
                if value_74:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l1076_f52cbb6b74_0.get()
                            _stmt_stack[-1].append(value_78)
                            if value_78.tag != 7:
                                raise PortableFault(1, None)
                            value_79 = value_78._read(0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = value_81.tag
                            value_83 = value_82 == 1
                            if value_83:
                                try:
                                    return "[object Object]"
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
                            value_84 = local_t2p_l1076_f52cbb6b74_0.get()
                            if value_84.tag != 7:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            local_t2p_l1080_1e6d6bb388_85 = _roots.bind(_Cell(value_85))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_87 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_87:
                                        break
                                    try:
                                        def value_88():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_89 = local_t2p_l1080_1e6d6bb388_85.get()
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_90, value_91)
                                                    local_t2p_l1081_3a73078b19_92 = value_92
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_94 = local_t2p_l1081_3a73078b19_92
                                                    value_95 = value_94 >= 0.0
                                                    if value_95:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_96 = local_t2p_l1080_1e6d6bb388_85.get()
                                                                if value_96 is None:
                                                                    raise PortableFault(1, None)
                                                                value_97 = value_96.get()
                                                                value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                                                                if value_98 is None:
                                                                    raise PortableFault(1, None)
                                                                value_99 = value_98.get()
                                                                value_100 = local_t2p_l1081_3a73078b19_92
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
                                                                local_t2p_l1082_f5e6d694dc_103 = value_103
                                                                _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_103)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_105 = local_t2p_l1082_f5e6d694dc_103
                                                                if value_105 is None:
                                                                    raise PortableFault(1, None)
                                                                value_106 = value_105.get()
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                                                                value_108 = value_107
                                                                if not value_107:
                                                                    value_109 = local_t2p_l1082_f5e6d694dc_103
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                                                                    value_112 = value_111 != ""
                                                                    value_108 = value_112
                                                                value_113 = value_108
                                                                if not value_108:
                                                                    value_114 = local_t2p_l1082_f5e6d694dc_103
                                                                    if value_114 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_115 = value_114.get()
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = _storage._copy_722c8d56560652(value_116, False)
                                                                    _stmt_stack[-1].append(value_117)
                                                                    value_118 = _Cell(value_117)
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.get()
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = _Cell(value_120)
                                                                    _stmt_stack[-1].append(value_121)
                                                                    value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_118, value_121)
                                                                    value_123 = not (value_122)
                                                                    value_113 = value_123
                                                                if value_113:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("[object Object]")
                                                                else:
                                                                    pass
                                                            try:
                                                                value_124 = local_t2p_l1076_f52cbb6b74_0.get()
                                                                if value_124.tag != 7:
                                                                    raise PortableFault(1, None)
                                                                value_125 = value_124._read(0)
                                                                local_t2p_l1083_5432959034_125 = _roots.bind(_Cell(value_125))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_127 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_127:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_128 = local_t2p_l1083_5432959034_125.get()
                                                                                    _stmt_stack[-1].append(value_128)
                                                                                    value_129 = _Cell(value_128)
                                                                                    _stmt_stack[-1].append(value_129)
                                                                                    value_130 = _Cell("constructor")
                                                                                    _stmt_stack[-1].append(value_130)
                                                                                    value_131 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_129, value_130)
                                                                                    local_t2p_l1084_e30b5e190e_131 = value_131
                                                                                with _roots.heap.statement_context:
                                                                                    value_133 = local_t2p_l1084_e30b5e190e_131
                                                                                    value_134 = value_133 >= 0.0
                                                                                    if value_134:
                                                                                        def value_135():
                                                                                            nonlocal local_t2p_l1081_3a73078b19_92, local_t2p_l1084_e30b5e190e_131
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_136 = local_t2p_l1083_5432959034_125.get()
                                                                                                    if value_136 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_137 = value_136.get()
                                                                                                    value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                                                                                                    if value_138 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_139 = value_138.get()
                                                                                                    value_140 = local_t2p_l1084_e30b5e190e_131
                                                                                                    value_141 = value_140
                                                                                                    if math.isnan(value_141):
                                                                                                        value_141 = 0
                                                                                                    elif math.isinf(value_141):
                                                                                                        value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                                                                                                    else:
                                                                                                        value_141 = int(value_141)
                                                                                                    value_142 = int(value_141) & ((1 << 64) - 1)
                                                                                                    if value_142 < 0 or value_142 >= len(value_139.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_143 = value_139.cells[value_142].get()
                                                                                                    local_t2p_l1085_1218bcd9c5_143 = value_143
                                                                                                    _roots.scopes[-1].append(local_t2p_l1085_1218bcd9c5_143)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_145 = local_t2p_l1085_1218bcd9c5_143
                                                                                                    if value_145 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_146 = value_145.get()
                                                                                                    _stmt_stack[-1].append(value_146)
                                                                                                    value_147 = (value_146._fields[4].get() if value_146._addressed & (1 << 4) else value_146._fields[4])
                                                                                                    value_148 = value_147
                                                                                                    if not value_147:
                                                                                                        value_149 = local_t2p_l1085_1218bcd9c5_143
                                                                                                        if value_149 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_150 = value_149.get()
                                                                                                        _stmt_stack[-1].append(value_150)
                                                                                                        value_151 = (value_150._fields[8].get() if value_150._addressed & (1 << 8) else value_150._fields[8])
                                                                                                        value_152 = value_151 != ""
                                                                                                        value_148 = value_152
                                                                                                    value_153 = value_148
                                                                                                    if not value_148:
                                                                                                        value_154 = local_t2p_l1085_1218bcd9c5_143
                                                                                                        if value_154 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_155 = value_154.get()
                                                                                                        _stmt_stack[-1].append(value_155)
                                                                                                        value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                                                                                        _stmt_stack[-1].append(value_156)
                                                                                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                                                                                        _stmt_stack[-1].append(value_157)
                                                                                                        value_158 = _Cell(value_157)
                                                                                                        _stmt_stack[-1].append(value_158)
                                                                                                        value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_158)
                                                                                                        value_160 = not (value_159)
                                                                                                        value_153 = value_160
                                                                                                    value_161 = value_153
                                                                                                    if not value_153:
                                                                                                        value_162 = local_t2p_l1085_1218bcd9c5_143
                                                                                                        if value_162 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_163 = value_162.get()
                                                                                                        _stmt_stack[-1].append(value_163)
                                                                                                        value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                                                                                                        _stmt_stack[-1].append(value_164)
                                                                                                        value_165 = _storage._read_tag_722c8d56560652(value_164, _roots.operands[-1])
                                                                                                        value_166 = value_165 != 7
                                                                                                        value_161 = value_166
                                                                                                    if value_161:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            raise _Return("[object Object]")
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_167 = local_t2p_l1085_1218bcd9c5_143
                                                                                                    if value_167 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_168 = value_167.get()
                                                                                                    _stmt_stack[-1].append(value_168)
                                                                                                    value_169 = (value_168._fields[1].get() if value_168._addressed & (1 << 1) else value_168._fields[1])
                                                                                                    _stmt_stack[-1].append(value_169)
                                                                                                    value_170 = _storage._copy_722c8d56560652(value_169, False)
                                                                                                    _stmt_stack[-1].append(value_170)
                                                                                                    value_171 = _Cell(value_170)
                                                                                                    _stmt_stack[-1].append(value_171)
                                                                                                    value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, value_171)
                                                                                                    local_t2p_l1086_57a3be4a1d_172 = value_172
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_174 = local_t2p_l1086_57a3be4a1d_172
                                                                                                    value_175 = value_174 == ""
                                                                                                    if value_175:
                                                                                                        value_176 = "[object Object]"
                                                                                                    else:
                                                                                                        value_177 = local_t2p_l1086_57a3be4a1d_172
                                                                                                        value_178 = value_177 + ">"
                                                                                                        value_179 = "#<" + value_178
                                                                                                        value_176 = value_179
                                                                                                    raise _Return(value_176)
                                                                                        value_135()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    value_180 = local_t2p_l1083_5432959034_125.get()
                                                                                    _stmt_stack[-1].append(value_180)
                                                                                    value_181 = _Cell(value_180)
                                                                                    _stmt_stack[-1].append(value_181)
                                                                                    value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_181)
                                                                                    _stmt_stack[-1].append(value_182)
                                                                                    local_t2p_l1087_3316335c97_182 = value_182
                                                                                    _roots.scopes[-1].append(local_t2p_l1087_3316335c97_182)
                                                                                with _roots.heap.statement_context:
                                                                                    value_184 = local_t2p_l1087_3316335c97_182
                                                                                    value_185 = _storage._read_tag_722c8d56560652(value_184, _roots.operands[-1])
                                                                                    value_186 = value_185 != 7
                                                                                    if value_186:
                                                                                        def value_187():
                                                                                            nonlocal local_t2p_l1081_3a73078b19_92, local_t2p_l1084_e30b5e190e_131
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Return("[object Object]")
                                                                                        value_187()
                                                                                    else:
                                                                                        pass
                                                                                try:
                                                                                    value_188 = local_t2p_l1087_3316335c97_182
                                                                                    if value_188.tag != 7:
                                                                                        raise PortableFault(1, None)
                                                                                    value_189 = value_188._read(0)
                                                                                    local_t2p_l1083_5432959034_125.value = value_189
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
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_190 = local_t2p_l1080_1e6d6bb388_85.get()
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    local_t2p_l1088_6ec90a5108_192 = value_192
                                                    _roots.scopes[-1].append(local_t2p_l1088_6ec90a5108_192)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_194 = local_t2p_l1088_6ec90a5108_192
                                                    value_195 = _storage._read_tag_722c8d56560652(value_194, _roots.operands[-1])
                                                    value_196 = value_195 != 7
                                                    if value_196:
                                                        with _roots.heap.statement_context:
                                                            raise _Return("[object Object]")
                                                    else:
                                                        pass
                                                try:
                                                    value_197 = local_t2p_l1088_6ec90a5108_192
                                                    if value_197.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_198 = value_197._read(0)
                                                    local_t2p_l1080_1e6d6bb388_85.value = value_198
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_88()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_199 = local_t2p_l1076_f52cbb6b74_0.get()
                _stmt_stack[-1].append(value_199)
                if value_199.tag != 7:
                    raise PortableFault(1, None)
                value_200 = value_199._read(0)
                _stmt_stack[-1].append(value_200)
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200.get()
                _stmt_stack[-1].append(value_201)
                value_202 = (value_201._fields[8].get() if value_201._addressed & (1 << 8) else value_201._fields[8])
                value_203 = value_202 == "process"
                if value_203:
                    try:
                        return "#<process>"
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
                value_204 = _Cell("t2p: property diagnostics need the original native receiver profile")
                _stmt_stack[-1].append(value_204)
                value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_204)
                _stmt_stack[-1].append(value_205)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40 = False
def fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2, local_t2p_l1098_5d247c8d0c_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40"
    global _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40 = True
    with state._heap.frame(state, (local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2, local_t2p_l1098_5d247c8d0c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1095_baf5403672_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1096_5d05e007d6_1.get()
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                state._heap.poll()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1097_e0f447ecb2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1098_5d247c8d0c_3.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_7, value_11, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef = False
def fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, local_t2p_l1250_b33f2a40c3_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef"
    global _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef = True
    with state._heap.frame(state, (local_t2p_l1250_b33f2a40c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l1251_5e5d7c8318_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l1251_5e5d7c8318_2)
                    value_5 = value_4
                local_t2p_l1252_ccf57baf2e_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1252_ccf57baf2e_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1253_e44fae6421_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l1253_e44fae6421_6
                            value_9 = local_t2p_l1250_b33f2a40c3_0.get()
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
                                value_16 = local_t2p_l1252_ccf57baf2e_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(True))
                                    value_19 = len(value_17.cells)
                                    value_17.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                                    if value_17.capacity != value_18:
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
                                value_20 = local_t2p_l1253_e44fae6421_6
                                value_21 = value_20 + 1.0
                                local_t2p_l1253_e44fae6421_6 = value_21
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
                value_22 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1250_b33f2a40c3_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1252_ccf57baf2e_5
                value_29 = value_28
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l1250_b33f2a40c3_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = len(value_31.cells)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        value_34 = float(value_33)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(value_34, True, False, False, True)
                        local_t2p_l1254_322aa9bc6c_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l1254_322aa9bc6c_35)
                    value_38 = value_37
                value_39 = value_38
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (value_27, value_29, value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_25, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = value_42
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_43,))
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf = False
def fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, local_t2p_l1264_205ab2dc4c_0):
    "Generated function: fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf"
    global _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf = True
    with state._heap.frame(state, (local_t2p_l1264_205ab2dc4c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l1265_ed8f8ec145_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l1265_ed8f8ec145_2)
                    value_5 = value_4
                local_t2p_l1266_4b898b4f34_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1266_4b898b4f34_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1264_205ab2dc4c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_9)
                local_t2p_l1267_d33e6ac9cb_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1268_099379b84d_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l1268_099379b84d_11
                            value_14 = local_t2p_l1267_d33e6ac9cb_10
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
                                value_17 = local_t2p_l1266_4b898b4f34_5
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1264_205ab2dc4c_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1268_099379b84d_11
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_21, value_23)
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
                                value_27 = local_t2p_l1268_099379b84d_11
                                value_28 = value_27 + 1.0
                                local_t2p_l1268_099379b84d_11 = value_28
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
                value_29 = local_t2p_l1266_4b898b4f34_5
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

_linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097 = False
def fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097(state, local_t2p_l1334_c303ee934b_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097"
    global _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097 = True
    with state._heap.frame(state, (local_t2p_l1334_c303ee934b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1334_c303ee934b_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1335_3202cb875a_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1335_3202cb875a_5)
                    value_8 = value_7
                local_t2p_l1336_2c2947d66e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = [_Cell(item) for item in ("break", "case", "catch", "class", "const", "continue", "debugger", "default", "delete", "do", "else", "enum", "export", "extends", "false", "finally", "for", "function", "if", "import", "in", "instanceof", "new", "null", "return", "super", "switch", "this", "throw", "true", "try", "typeof", "var", "void", "while", "with",)]
                        value_11 = _Vector(value_10, 36)
                        local_t2p_l1337_2c99b6794c_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1337_2c99b6794c_11)
                    value_14 = value_13
                local_t2p_l1338_7ba322e636_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1339_d829d05837_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1340_856eb1152f_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_18 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_18:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l1339_d829d05837_15
                                    value_20 = local_t2p_l1336_2c2947d66e_8
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = len(value_21.cells)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    value_24 = float(value_23)
                                    value_25 = value_19 < value_24
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l1336_2c2947d66e_8
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = local_t2p_l1339_d829d05837_15
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_28.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_28.cells[value_31].get()
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_33)
                                        value_26 = value_34
                                    value_35 = value_26
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_35:
                                    break
                                try:
                                    try:
                                        value_36 = local_t2p_l1339_d829d05837_15
                                        value_37 = value_36 + 1.0
                                        local_t2p_l1339_d829d05837_15 = value_37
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
                            value_38 = local_t2p_l1339_d829d05837_15
                            value_39 = local_t2p_l1336_2c2947d66e_8
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_38 == value_43
                            if value_44:
                                try:
                                    value_45 = local_t2p_l1340_856eb1152f_16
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
                            value_46 = local_t2p_l1339_d829d05837_15
                            local_t2p_l1341_bd7abc058d_46 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_48 = local_t2p_l1339_d829d05837_15
                                    value_49 = local_t2p_l1336_2c2947d66e_8
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = len(value_50.cells)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    value_53 = float(value_52)
                                    value_54 = value_48 < value_53
                                    value_55 = value_54
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_55:
                                    break
                                try:
                                    try:
                                        value_56 = local_t2p_l1336_2c2947d66e_8
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_58 = local_t2p_l1339_d829d05837_15
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_57.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_57.cells[value_60].get()
                                        local_t2p_l1342_ce08cb95c6_61 = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l1342_ce08cb95c6_61
                                        value_64 = value_63 == 36.0
                                        value_65 = value_64
                                        if not value_64:
                                            value_66 = local_t2p_l1342_ce08cb95c6_61
                                            value_67 = value_66 == 95.0
                                            value_65 = value_67
                                        value_68 = value_65
                                        if not value_65:
                                            value_69 = local_t2p_l1342_ce08cb95c6_61
                                            value_70 = value_69 >= 65.0
                                            value_71 = value_70
                                            if value_70:
                                                value_72 = local_t2p_l1342_ce08cb95c6_61
                                                value_73 = value_72 <= 90.0
                                                value_71 = value_73
                                            value_68 = value_71
                                        value_74 = value_68
                                        if not value_68:
                                            value_75 = local_t2p_l1342_ce08cb95c6_61
                                            value_76 = value_75 >= 97.0
                                            value_77 = value_76
                                            if value_76:
                                                value_78 = local_t2p_l1342_ce08cb95c6_61
                                                value_79 = value_78 <= 122.0
                                                value_77 = value_79
                                            value_74 = value_77
                                        value_80 = value_74
                                        if not value_74:
                                            value_81 = local_t2p_l1339_d829d05837_15
                                            value_82 = local_t2p_l1341_bd7abc058d_46
                                            value_83 = value_81 > value_82
                                            value_84 = value_83
                                            if value_83:
                                                value_85 = local_t2p_l1342_ce08cb95c6_61
                                                value_86 = value_85 >= 48.0
                                                value_84 = value_86
                                            value_87 = value_84
                                            if value_84:
                                                value_88 = local_t2p_l1342_ce08cb95c6_61
                                                value_89 = value_88 <= 57.0
                                                value_87 = value_89
                                            value_80 = value_87
                                        value_90 = not (value_80)
                                        if value_90:
                                            def value_91():
                                                nonlocal local_t2p_l1339_d829d05837_15, local_t2p_l1340_856eb1152f_16, local_t2p_l1341_bd7abc058d_46, local_t2p_l1342_ce08cb95c6_61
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
                                            value_91()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_92 = local_t2p_l1339_d829d05837_15
                                        value_93 = value_92 + 1.0
                                        local_t2p_l1339_d829d05837_15 = value_93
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
                            value_94 = local_t2p_l1341_bd7abc058d_46
                            value_95 = local_t2p_l1339_d829d05837_15
                            value_96 = value_94 == value_95
                            if value_96:
                                try:
                                    value_97 = -(1.0)
                                    return value_97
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
                            value_98 = local_t2p_l1336_2c2947d66e_8
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l1341_bd7abc058d_46
                            value_101 = value_100
                            if math.isnan(value_101):
                                value_101 = 0
                            elif math.isinf(value_101):
                                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                            else:
                                value_101 = int(value_101)
                            value_102 = int(value_101) & ((1 << 64) - 1)
                            value_103 = local_t2p_l1339_d829d05837_15
                            value_104 = value_103
                            if math.isnan(value_104):
                                value_104 = 0
                            elif math.isinf(value_104):
                                value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                            else:
                                value_104 = int(value_104)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            if value_102 < 0 or value_105 < value_102 or value_105 > len(value_99.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_106 = _roots.keep(bytearray())
                            for value_107 in range(value_102, value_105):
                                value_108 = _roots.keep(value_99.cells[value_107].get())
                                if not (0 <= value_108 <= 65535) or int(value_108) != value_108:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_109 = int(value_108)
                                value_106.append(value_109 & 255)
                                value_106.append(value_109 >> 8)
                            try:
                                value_110 = value_106.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            local_t2p_l1343_5f626a2bcc_110 = value_110
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l1344_a1f778db97_111 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_113 = local_t2p_l1344_a1f778db97_111
                                        value_114 = local_t2p_l1338_7ba322e636_14.get()
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114.get()
                                        value_116 = len(value_115.cells)
                                        value_117 = int(value_116) & ((1 << 64) - 1)
                                        value_118 = float(value_117)
                                        value_119 = value_113 < value_118
                                        value_120 = value_119
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_120:
                                        break
                                    try:
                                        def value_121():
                                            nonlocal local_t2p_l1339_d829d05837_15, local_t2p_l1340_856eb1152f_16, local_t2p_l1341_bd7abc058d_46, local_t2p_l1343_5f626a2bcc_110, local_t2p_l1344_a1f778db97_111
                                            with _roots.heap.statement_context:
                                                value_122 = local_t2p_l1343_5f626a2bcc_110
                                                value_123 = local_t2p_l1338_7ba322e636_14.get()
                                                _stmt_stack[-1].append(value_123)
                                                if value_123 is None:
                                                    raise PortableFault(1, None)
                                                value_124 = value_123.get()
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = local_t2p_l1344_a1f778db97_111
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
                                                value_129 = value_122 == value_128
                                                if value_129:
                                                    with _roots.heap.statement_context:
                                                        value_130 = -(1.0)
                                                        return (value_130,)
                                                else:
                                                    pass
                                        _forwarded = value_121()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_131():
                                            nonlocal local_t2p_l1339_d829d05837_15, local_t2p_l1340_856eb1152f_16, local_t2p_l1341_bd7abc058d_46, local_t2p_l1343_5f626a2bcc_110, local_t2p_l1344_a1f778db97_111
                                            try:
                                                value_132 = local_t2p_l1344_a1f778db97_111
                                                value_133 = value_132 + 1.0
                                                local_t2p_l1344_a1f778db97_111 = value_133
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_131()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_134 = local_t2p_l1340_856eb1152f_16
                            value_135 = value_134 + 1.0
                            local_t2p_l1340_856eb1152f_16 = value_135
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
                                    value_136 = local_t2p_l1339_d829d05837_15
                                    value_137 = local_t2p_l1336_2c2947d66e_8
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = len(value_138.cells)
                                    value_140 = int(value_139) & ((1 << 64) - 1)
                                    value_141 = float(value_140)
                                    value_142 = value_136 < value_141
                                    value_143 = value_142
                                    if value_142:
                                        value_144 = local_t2p_l1336_2c2947d66e_8
                                        if value_144 is None:
                                            raise PortableFault(1, None)
                                        value_145 = value_144.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l1339_d829d05837_15
                                        value_147 = value_146
                                        if math.isnan(value_147):
                                            value_147 = 0
                                        elif math.isinf(value_147):
                                            value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                        else:
                                            value_147 = int(value_147)
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        if value_148 < 0 or value_148 >= len(value_145.cells):
                                            raise PortableFault(1, None)
                                        value_149 = value_145.cells[value_148].get()
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_150)
                                        value_143 = value_151
                                    value_152 = value_143
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_152:
                                    break
                                try:
                                    try:
                                        value_153 = local_t2p_l1339_d829d05837_15
                                        value_154 = value_153 + 1.0
                                        local_t2p_l1339_d829d05837_15 = value_154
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
                            value_155 = local_t2p_l1339_d829d05837_15
                            value_156 = local_t2p_l1336_2c2947d66e_8
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = len(value_157.cells)
                            value_159 = int(value_158) & ((1 << 64) - 1)
                            value_160 = float(value_159)
                            value_161 = value_155 == value_160
                            if value_161:
                                try:
                                    value_162 = local_t2p_l1340_856eb1152f_16
                                    return value_162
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
                            value_163 = local_t2p_l1336_2c2947d66e_8
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l1339_d829d05837_15
                            value_166 = value_165
                            if math.isnan(value_166):
                                value_166 = 0
                            elif math.isinf(value_166):
                                value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                            else:
                                value_166 = int(value_166)
                            value_167 = int(value_166) & ((1 << 64) - 1)
                            if value_167 < 0 or value_167 >= len(value_164.cells):
                                raise PortableFault(1, None)
                            value_168 = value_164.cells[value_167].get()
                            value_169 = value_168 != 44.0
                            if value_169:
                                try:
                                    value_170 = -(1.0)
                                    return value_170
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
                            value_171 = local_t2p_l1339_d829d05837_15
                            value_172 = value_171 + 1.0
                            local_t2p_l1339_d829d05837_15 = value_172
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
            try:
                value_173 = local_t2p_l1340_856eb1152f_16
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

_linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3 = False
def fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(value_4)
                            _stmt_stack[-1].append(value_5)
                            value_6 = "AsyncFunction"
                            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_6,))
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = value_9
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_10,))
                            _stmt_stack[-1].append(value_11)
                            local_t2p_l1380_0cf11bbdad_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l1380_0cf11bbdad_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1380_0cf11bbdad_11
                            if value_13.tag != 7:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("AsyncFunction")
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(1.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_15, value_16, value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l1380_0cf11bbdad_11
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("prototype")
                            _stmt_stack[-1].append(value_22)
                            value_23 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = value_23
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, value_22, value_26, value_27, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_31 = local_t2p_l1380_0cf11bbdad_11
                            value_32 = _storage._copy_722c8d56560652(value_31, False)
                            state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.value, value_32)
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
                value_33 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.get()
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1 = False
def fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1(state, local_t2p_l1489_0387b22330_0, local_t2p_l1490_39ba8a5477_1, local_t2p_l1491_dd7adf9f24_2, local_t2p_l1492_348720cefc_3):
    "Generated function: fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1"
    global _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1 = True
    with state._heap.frame(state, (local_t2p_l1489_0387b22330_0, local_t2p_l1490_39ba8a5477_1, local_t2p_l1491_dd7adf9f24_2, local_t2p_l1492_348720cefc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1489_0387b22330_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1489_0387b22330_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1491_dd7adf9f24_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1492_348720cefc_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_11, value_14, value_16)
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
                value_18 = local_t2p_l1490_39ba8a5477_1.get()
                value_19 = value_18 == ""
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: this noncallable source expression needs its original callsite diagnostic")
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
                value_22 = local_t2p_l1490_39ba8a5477_1.get()
                value_23 = value_22 + " is not a function"
                value_24 = "(intermediate value)" + value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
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

def fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1):
    "Generated function: fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6"
    with state._heap.frame(state, (local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1562_371ed14b4b_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1562_371ed14b4b_3)
                    value_6 = value_5
                local_t2p_l1563_0b31a137e5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1563_0b31a137e5_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_8 = local_t2p_l1561_edcb7472f4_1.get()
                    local_t2p_l1564_e5776ec7dd_8 = value_8
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l1564_e5776ec7dd_8
                            value_11 = local_t2p_l1560_43509ccb20_0.get()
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
                                value_18 = local_t2p_l1563_0b31a137e5_6
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1560_43509ccb20_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1564_e5776ec7dd_8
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
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = value_19.capacity
                                try:
                                    value_19.cells.append(_Cell(value_26))
                                    value_28 = len(value_19.cells)
                                    value_19.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                                    if value_19.capacity != value_27:
                                        value_19.owner = object()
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
                                value_29 = local_t2p_l1564_e5776ec7dd_8
                                value_30 = value_29 + 1.0
                                local_t2p_l1564_e5776ec7dd_8 = value_30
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
                value_31 = local_t2p_l1563_0b31a137e5_6
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685 = False
def fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, local_t2p_l1565_1c867710b4_0, local_t2p_l1566_95039040d1_1):
    "Generated function: fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685"
    global _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685 = True
    with state._heap.frame(state, (local_t2p_l1565_1c867710b4_0, local_t2p_l1566_95039040d1_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.argument(local_t2p_l1565_1c867710b4_0, local_t2p_l1566_95039040d1_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1566_95039040d1_1.get()
                value_4 = local_t2p_l1565_1c867710b4_0.get()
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
                        value_10 = local_t2p_l1565_1c867710b4_0.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = local_t2p_l1566_95039040d1_1.get()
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
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_17)
                return value_17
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

def fn_t2p_rt_core_ts_frameText_106713____718ef05086(state, local_t2p_l1588_00f54d98b5_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_frameText_106713____718ef05086"
    with state._heap.frame(state, (local_t2p_l1588_00f54d98b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1588_00f54d98b5_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = value_4 == ""
                if value_5:
                    value_6 = "<anonymous>"
                else:
                    value_7 = local_t2p_l1588_00f54d98b5_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_6 = value_9
                local_t2p_l1589_cb5f17c588_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1588_00f54d98b5_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                if value_13:
                    value_15 = local_t2p_l1589_cb5f17c588_9
                    value_16 = "new " + value_15
                    value_14 = value_16
                else:
                    value_17 = local_t2p_l1589_cb5f17c588_9
                    value_14 = value_17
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

_linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d = False
def fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state):
    "Generated function: fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d"
    global _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_ce16abd79699d0(value_1, _roots.operands[-1])
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("URIError")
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("URIError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_12 = state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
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

_linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008 = False
def fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, local_t2p_l1657_176301b59b_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008"
    global _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008 = True
    with state._heap.frame(state, (local_t2p_l1657_176301b59b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1657_176301b59b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    value_6 = local_t2p_l1657_176301b59b_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_8)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l1657_176301b59b_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_722c8d56560652(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_12)
                    value_5 = value_13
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

def fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, local_t2p_l1658_8720df9d88_0, local_t2p_l1659_bbf23fe095_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085"
    with state._heap.frame(state, (local_t2p_l1658_8720df9d88_0, local_t2p_l1659_bbf23fe095_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = local_t2p_l1659_bbf23fe095_1.get()
                        value_7 = _storage._read_tag_722c8d56560652(value_6, None)
                        value_8 = value_7 == 0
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
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                if value_11:
                    try:
                        value_12 = local_t2p_l1659_bbf23fe095_1.get()
                        value_13 = _storage._read_tag_722c8d56560652(value_12, None)
                        value_14 = value_13 == 1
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
                value_15 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 2
                if value_17:
                    try:
                        value_18 = local_t2p_l1659_bbf23fe095_1.get()
                        value_19 = _storage._read_tag_722c8d56560652(value_18, None)
                        value_20 = value_19 == 2
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l1658_8720df9d88_0.get()
                            if value_22.tag != 2:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            value_24 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_24.tag != 2:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_23 == value_25
                            value_21 = value_26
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
                value_27 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 3
                if value_29:
                    try:
                        value_30 = local_t2p_l1659_bbf23fe095_1.get()
                        value_31 = _storage._read_tag_722c8d56560652(value_30, None)
                        value_32 = value_31 == 3
                        value_33 = value_32
                        if value_32:
                            value_34 = local_t2p_l1658_8720df9d88_0.get()
                            if value_34.tag != 3:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            value_36 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_36.tag != 3:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            value_38 = value_35 == value_37
                            value_33 = value_38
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
                value_39 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 == 5
                if value_41:
                    try:
                        value_42 = local_t2p_l1659_bbf23fe095_1.get()
                        value_43 = _storage._read_tag_722c8d56560652(value_42, None)
                        value_44 = value_43 == 5
                        value_45 = value_44
                        if value_44:
                            value_46 = local_t2p_l1658_8720df9d88_0.get()
                            if value_46.tag != 5:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            value_48 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_48.tag != 5:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            value_50 = value_47 == value_49
                            value_45 = value_50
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
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                value_53 = value_52 == 4
                if value_53:
                    try:
                        value_54 = local_t2p_l1659_bbf23fe095_1.get()
                        value_55 = _storage._read_tag_722c8d56560652(value_54, None)
                        value_56 = value_55 == 4
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l1658_8720df9d88_0.get()
                            if value_58.tag != 4:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            value_60 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_60.tag != 4:
                                raise PortableFault(1, None)
                            value_61 = value_60._read(0)
                            value_62 = value_59 == value_61
                            value_57 = value_62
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
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._read_tag_722c8d56560652(value_63, _roots.operands[-1])
                value_65 = value_64 == 6
                if value_65:
                    try:
                        value_66 = local_t2p_l1659_bbf23fe095_1.get()
                        value_67 = _storage._read_tag_722c8d56560652(value_66, None)
                        value_68 = value_67 == 6
                        value_69 = value_68
                        if value_68:
                            value_70 = local_t2p_l1658_8720df9d88_0.get()
                            if value_70.tag != 6:
                                raise PortableFault(1, None)
                            value_71 = value_70._read(0)
                            value_72 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_72.tag != 6:
                                raise PortableFault(1, None)
                            value_73 = value_72._read(0)
                            value_74 = _reference_identity(value_71) == _reference_identity(value_73)
                            value_69 = value_74
                        return value_69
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
                value_75 = local_t2p_l1658_8720df9d88_0.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._read_tag_722c8d56560652(value_75, _roots.operands[-1])
                value_77 = value_76 == 8
                if value_77:
                    try:
                        value_78 = local_t2p_l1659_bbf23fe095_1.get()
                        value_79 = _storage._read_tag_722c8d56560652(value_78, None)
                        value_80 = value_79 == 8
                        value_81 = value_80
                        if value_80:
                            value_82 = local_t2p_l1658_8720df9d88_0.get()
                            if value_82.tag != 8:
                                raise PortableFault(1, None)
                            value_83 = value_82._read(0)
                            value_84 = local_t2p_l1659_bbf23fe095_1.get()
                            if value_84.tag != 8:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            value_86 = value_83 == value_85
                            value_81 = value_86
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
            try:
                value_87 = local_t2p_l1659_bbf23fe095_1.get()
                value_88 = _storage._read_tag_722c8d56560652(value_87, None)
                value_89 = value_88 == 7
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l1658_8720df9d88_0.get()
                    if value_91.tag != 7:
                        raise PortableFault(1, None)
                    value_92 = value_91._read(0)
                    value_93 = local_t2p_l1659_bbf23fe095_1.get()
                    if value_93.tag != 7:
                        raise PortableFault(1, None)
                    value_94 = value_93._read(0)
                    value_95 = _reference_identity(value_92) == _reference_identity(value_94)
                    value_90 = value_95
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

_linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8 = False
def fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2):
    "Generated function: fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8"
    global _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8 = True
    with state._heap.frame(state, (local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a.get()
                value_5 = value_4 + 1.0
                if 4294967296.0 == 0.0:
                    value_6 = float('nan')
                else:
                    try:
                        value_6 = math.fmod(value_5, 4294967296.0)
                    except ValueError:
                        value_6 = float('nan')
                state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a.value = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1664_c9faccc141_0.get()
                        value_8 = local_t2p_l1665_b144d6a97b_1.get()
                        value_9 = local_t2p_l1666_30135c028e_2.get()
                        value_10 = state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a.get()
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(value_7, value_8, value_10, value_9)
                        local_t2p_l1667_c06ade3d60_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1667_c06ade3d60_11)
                    value_14 = value_13
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, (value_15,))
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

_linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3 = False
def fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_2, local_t2p_l1744_8831f91762_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3"
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3 = True
    with state._heap.frame(state, (local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_2, local_t2p_l1744_8831f91762_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1741_52cb2ec999_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1741_52cb2ec999_0.get()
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
                        value_13 = value_12 == 11
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l1742_86d2310fff_1.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                            value_17 = value_16 == 4
                            value_14 = value_17
                        value_18 = value_14
                        if value_14:
                            value_19 = local_t2p_l1742_86d2310fff_1.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19.tag != 4:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            value_21 = value_20 == "prototype"
                            value_18 = value_21
                        if value_18:
                            _stmt_stack.append([])
                            try:
                                value_22 = _Cell("Classes may not have a static property named 'prototype'")
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_22)
                                _stmt_stack[-1].append(value_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_24 = local_t2p_l1741_52cb2ec999_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1742_86d2310fff_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_26, value_29)
                        local_t2p_l1745_aac493346b_30 = value_30
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1745_aac493346b_30
                        value_33 = value_32 >= 0.0
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l1741_52cb2ec999_0.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35.tag != 7:
                                raise PortableFault(1, None)
                            value_36 = value_35._read(0)
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                            _stmt_stack[-1].append(value_38)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l1745_aac493346b_30
                            value_41 = value_40
                            if math.isnan(value_41):
                                value_41 = 0
                            elif math.isinf(value_41):
                                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                            else:
                                value_41 = int(value_41)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            if value_42 < 0 or value_42 >= len(value_39.cells):
                                raise PortableFault(1, None)
                            value_43 = value_39.cells[value_42].get()
                            _stmt_stack[-1].append(value_43)
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = (value_44._fields[7].get() if value_44._addressed & (1 << 7) else value_44._fields[7])
                            value_46 = not (value_45)
                            value_34 = value_46
                        if value_34:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l1742_86d2310fff_1.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_49)
                                value_51 = value_50 + ""
                                value_52 = "Cannot redefine property: " + value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53)
                                _stmt_stack[-1].append(value_54)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_55 = local_t2p_l1741_52cb2ec999_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1742_86d2310fff_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l1743_be3afb5a83_2.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l1744_8831f91762_3.get()
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, value_57, value_60, value_63, value_65, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216 = False
def fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, local_t2p_l1756_25fbec2ec3_0, local_t2p_l1757_1d9acc1885_1, local_t2p_l1758_fe53652931_2, local_t2p_l1759_d77ab98d2b_3):
    "Generated function: fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216"
    global _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216 = True
    with state._heap.frame(state, (local_t2p_l1756_25fbec2ec3_0, local_t2p_l1757_1d9acc1885_1, local_t2p_l1758_fe53652931_2, local_t2p_l1759_d77ab98d2b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1756_25fbec2ec3_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1758_fe53652931_2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_12)
                        value_14 = value_13 + " is not a function"
                        value_15 = "" + value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                value_18 = local_t2p_l1756_25fbec2ec3_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1757_1d9acc1885_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1759_d77ab98d2b_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_20, value_23, value_25)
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

_linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c = False
def fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c(state, local_t2p_l1804_e97a3c71a2_0, local_t2p_l1805_e6b1443515_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c"
    global _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c = True
    with state._heap.frame(state, (local_t2p_l1804_e97a3c71a2_0, local_t2p_l1805_e6b1443515_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1804_e97a3c71a2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("valueOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1 = False
def fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, local_t2p_l1810_149d83d473_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1"
    global _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1 = True
    with state._heap.frame(state, (local_t2p_l1810_149d83d473_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1810_149d83d473_0.get()
                    value_3 = _storage._read_tag_722c8d56560652(value_2, None)
                    local_t2p_l1811_fc8bc43709_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1811_fc8bc43709_3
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
                            value_7 = local_t2p_l1811_fc8bc43709_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "null"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l1811_fc8bc43709_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1811_fc8bc43709_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l1810_149d83d473_0.get()
                                                _stmt_stack[-1].append(value_12)
                                                if value_12.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_13 = value_12._read(0)
                                                if value_13:
                                                    value_14 = "true"
                                                else:
                                                    value_14 = "false"
                                                raise _Return(value_14)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        def value_15():
                                            nonlocal local_t2p_l1811_fc8bc43709_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l1811_fc8bc43709_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_18 = local_t2p_l1810_149d83d473_0.get()
                                                                if value_18.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_19 = value_18._read(0)
                                                                local_t2p_l1812_08ddfd15f3_19 = value_19
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_21 = local_t2p_l1812_08ddfd15f3_19
                                                            value_22 = value_21 == 0.0
                                                            if value_22:
                                                                value_23 = "0"
                                                            else:
                                                                value_24 = local_t2p_l1812_08ddfd15f3_19
                                                                value_25 = _roots.keep(_t2p_float_text(value_24, 64, "Decimal"))
                                                                value_23 = value_25
                                                            value_26 = _roots.keep(value_23)
                                                        value_27 = value_26 + ""
                                                        value_28 = "" + value_27
                                                        raise _Return(value_28)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1811_fc8bc43709_3
                                                        value_30 = value_29 == 5
                                                        if value_30:
                                                            with _roots.heap.statement_context:
                                                                value_31 = _Cell("t2p: an unpaired UTF-16 code unit cannot cross a scalar string boundary")
                                                                _stmt_stack[-1].append(value_31)
                                                                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_31)
                                                                _stmt_stack[-1].append(value_32)
                                                            with _roots.heap.statement_context:
                                                                raise _Return("")
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_33 = local_t2p_l1811_fc8bc43709_3
                                                                value_34 = value_33 == 4
                                                                if value_34:
                                                                    with _roots.heap.statement_context:
                                                                        value_35 = local_t2p_l1810_149d83d473_0.get()
                                                                        _stmt_stack[-1].append(value_35)
                                                                        if value_35.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_36 = value_35._read(0)
                                                                        raise _Return(value_36)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_37 = local_t2p_l1811_fc8bc43709_3
                                                                        value_38 = value_37 == 8
                                                                        if value_38:
                                                                            with _roots.heap.statement_context:
                                                                                value_39 = local_t2p_l1810_149d83d473_0.get()
                                                                                _stmt_stack[-1].append(value_39)
                                                                                if value_39.tag != 8:
                                                                                    raise PortableFault(1, None)
                                                                                value_40 = value_39._read(0)
                                                                                raise _Return(value_40)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_41 = local_t2p_l1811_fc8bc43709_3
                                                                                value_42 = value_41 == 6
                                                                                if value_42:
                                                                                    def value_43():
                                                                                        nonlocal local_t2p_l1811_fc8bc43709_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_44 = _Cell("Cannot convert a Symbol value to a string")
                                                                                            _stmt_stack[-1].append(value_44)
                                                                                            value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
                                                                                            _stmt_stack[-1].append(value_45)
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return("")
                                                                                    value_43()
                                                                                else:
                                                                                    def value_46():
                                                                                        nonlocal local_t2p_l1811_fc8bc43709_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_47 = local_t2p_l1811_fc8bc43709_3
                                                                                            value_48 = value_47 == 7
                                                                                            if value_48:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_49 = local_t2p_l1810_149d83d473_0.get()
                                                                                                    _stmt_stack[-1].append(value_49)
                                                                                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                                                                                    _stmt_stack[-1].append(value_50)
                                                                                                    value_51 = _Cell(value_50)
                                                                                                    _stmt_stack[-1].append(value_51)
                                                                                                    value_52 = _Cell("string")
                                                                                                    _stmt_stack[-1].append(value_52)
                                                                                                    value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_51, value_52)
                                                                                                    _stmt_stack[-1].append(value_53)
                                                                                                    value_54 = _Cell(value_53)
                                                                                                    _stmt_stack[-1].append(value_54)
                                                                                                    value_55 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_54)
                                                                                                    raise _Return(value_55)
                                                                                            else:
                                                                                                pass
                                                                                    value_46()
                                        value_15()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f = False
def fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f(state, local_t2p_l1880_657ac10569_0):
    "Generated function: fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f"
    global _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f = True
    with state._heap.frame(state, (local_t2p_l1880_657ac10569_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1880_657ac10569_0.get()
                value_3 = local_t2p_l1880_657ac10569_0.get()
                value_4 = value_2 != value_3
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1880_657ac10569_0.get()
                    if 0.0 == 0.0:
                        value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_7 = 1.0 / 0.0
                    value_8 = value_6 == value_7
                    value_5 = value_8
                value_9 = value_5
                if not value_5:
                    value_10 = local_t2p_l1880_657ac10569_0.get()
                    value_11 = -(1.0)
                    if 0.0 == 0.0:
                        value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                    else:
                        value_12 = value_11 / 0.0
                    value_13 = value_10 == value_12
                    value_9 = value_13
                value_14 = value_9
                if not value_9:
                    value_15 = local_t2p_l1880_657ac10569_0.get()
                    if 1.0 == 0.0:
                        value_16 = float('nan')
                    else:
                        try:
                            value_16 = math.fmod(value_15, 1.0)
                        except ValueError:
                            value_16 = float('nan')
                    value_17 = value_16 != 0.0
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1880_657ac10569_0.get()
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21)
                        local_t2p_l1881_7b0c7ba553_22 = value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1881_7b0c7ba553_22
                        value_27 = "The number " + value_26
                        value_28 = value_27 + " cannot be converted to a BigInt because it is not an integer"
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_25, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_31)
                        _stmt_stack[-1].append(value_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1880_657ac10569_0.get()
                value_35 = value_34 > 9007199254740992.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l1880_657ac10569_0.get()
                    value_38 = -(9007199254740992.0)
                    value_39 = value_37 < value_38
                    value_36 = value_39
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_40 = _Cell("t2p: BigInt of a number beyond 2^53 is not translated yet")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1880_657ac10569_0.get()
                value_44 = value_43 == 0.0
                if value_44:
                    value_45 = 0.0
                else:
                    value_46 = local_t2p_l1880_657ac10569_0.get()
                    value_45 = value_46
                value_47 = value_45
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_49)
                local_t2p_l1882_24408d83c1_50 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1882_24408d83c1_50
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1882_24408d83c1_50
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_55, value_59)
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

_linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7 = False
def fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7"
    global _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7 = True
    with state._heap.frame(state, (local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1889_15e4a43fb1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 8
                if value_5:
                    try:
                        value_6 = local_t2p_l1889_15e4a43fb1_0.get()
                        if value_6.tag != 8:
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
                value_8 = local_t2p_l1890_ed09ee3299_1.get()
                value_9 = value_8 + " requires that 'this' be a BigInt"
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
                _stmt_stack[-1].append(value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return "0"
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

_linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5 = False
def fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5(state, local_t2p_l1990_3d7817d003_0):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5"
    global _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5 = True
    with state._heap.frame(state, (local_t2p_l1990_3d7817d003_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1990_3d7817d003_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l1991_c8a5228dd7_4 = value_4
                _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1991_c8a5228dd7_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = not (value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1991_c8a5228dd7_4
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
                        local_t2p_l1992_067d0656f1_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l1992_067d0656f1_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_10, value_14, value_15, value_21)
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

_linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa = False
def fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa(state, local_t2p_l2011_a12269e2a2_0, local_t2p_l2012_bae27620fb_1, local_t2p_l2013_55024c2d40_2) -> str:
    "Generated function: fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa"
    global _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa = True
    with state._heap.frame(state, (local_t2p_l2011_a12269e2a2_0, local_t2p_l2012_bae27620fb_1, local_t2p_l2013_55024c2d40_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l2014_0259681da8_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l2014_0259681da8_4)
                    value_7 = value_6
                local_t2p_l2015_5f0ad967f0_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    value_9 = local_t2p_l2012_bae27620fb_1.get()
                    local_t2p_l2016_ca709060e8_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l2016_ca709060e8_9
                            value_12 = local_t2p_l2013_55024c2d40_2.get()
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
                                value_15 = local_t2p_l2011_a12269e2a2_0.get()
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_17 = local_t2p_l2016_ca709060e8_9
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
                                local_t2p_l2017_f3861869a8_20 = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l2018_b7ee36701f_21 = 4096.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l2018_b7ee36701f_21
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
                                                nonlocal local_t2p_l2016_ca709060e8_9, local_t2p_l2017_f3861869a8_20, local_t2p_l2018_b7ee36701f_21
                                                with _roots.heap.statement_context:
                                                    value_27 = local_t2p_l2017_f3861869a8_20
                                                    value_28 = local_t2p_l2018_b7ee36701f_21
                                                    if value_28 == 0.0:
                                                        value_29 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, value_28))
                                                    else:
                                                        value_29 = value_27 / value_28
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_30)
                                                    local_t2p_l2019_15fb981a03_31 = value_31
                                                with _roots.heap.statement_context:
                                                    value_33 = local_t2p_l2015_5f0ad967f0_7.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    if value_33 is None:
                                                        raise PortableFault(1, None)
                                                    value_34 = value_33.get()
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = local_t2p_l2019_15fb981a03_31
                                                    value_36 = value_35 < 10.0
                                                    if value_36:
                                                        value_38 = local_t2p_l2019_15fb981a03_31
                                                        value_39 = 48.0 + value_38
                                                        value_37 = value_39
                                                    else:
                                                        value_40 = local_t2p_l2019_15fb981a03_31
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
                                                    value_44 = local_t2p_l2017_f3861869a8_20
                                                    value_45 = local_t2p_l2019_15fb981a03_31
                                                    value_46 = local_t2p_l2018_b7ee36701f_21
                                                    value_47 = value_45 * value_46
                                                    value_48 = value_44 - value_47
                                                    local_t2p_l2017_f3861869a8_20 = value_48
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
                                                nonlocal local_t2p_l2016_ca709060e8_9, local_t2p_l2017_f3861869a8_20, local_t2p_l2018_b7ee36701f_21
                                                try:
                                                    value_50 = local_t2p_l2018_b7ee36701f_21
                                                    if 16.0 == 0.0:
                                                        value_51 = float('nan') if value_50 == 0.0 or math.isnan(value_50) else math.copysign(float('inf'), value_50 * math.copysign(1.0, 16.0))
                                                    else:
                                                        value_51 = value_50 / 16.0
                                                    local_t2p_l2018_b7ee36701f_21 = value_51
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
                                value_52 = local_t2p_l2016_ca709060e8_9
                                value_53 = value_52 + 1.0
                                local_t2p_l2016_ca709060e8_9 = value_53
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
                value_54 = local_t2p_l2015_5f0ad967f0_7.get()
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
                value_58 = local_t2p_l2015_5f0ad967f0_7.get()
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

_linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422 = False
def fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422(state, local_t2p_l2110_cc7109ba0f_0, local_t2p_l2111_6ade49251f_1):
    "Generated function: fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422"
    global _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422 = True
    with state._heap.frame(state, (local_t2p_l2110_cc7109ba0f_0, local_t2p_l2111_6ade49251f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2110_cc7109ba0f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2112_efb6af0976_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2112_efb6af0976_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2111_6ade49251f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2113_72e716c4eb_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2113_72e716c4eb_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2111_6ade49251f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_18)
                local_t2p_l2114_3c49b0c4ba_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2114_3c49b0c4ba_19
                value_22 = local_t2p_l2114_3c49b0c4ba_19
                value_23 = value_21 != value_22
                if value_23:
                    if 0.0 == 0.0:
                        value_25 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_25 = 1.0 / 0.0
                    value_24 = value_25
                else:
                    value_26 = local_t2p_l2114_3c49b0c4ba_19
                    value_27 = value_26
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                    _stmt_stack[-1].append(value_28)
                    state._heap.poll()
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_29)
                    value_24 = value_30
                local_t2p_l2115_20f3613a15_30 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2112_efb6af0976_7
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2113_72e716c4eb_12
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2115_20f3613a15_30
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2112_efb6af0976_7
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_37, value_38, value_44)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481(state, value_33, value_35, value_46)
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                _stmt_stack[-1].append(value_49)
                state._heap.poll()
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc = False
def fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, local_t2p_l2347_7bbaf5969e_0):
    "Generated function: fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc"
    global _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc, unit_716063a2aab9
    if not _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc:
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc = True
    with state._heap.frame(state, (local_t2p_l2347_7bbaf5969e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2348_bc727b0b5f_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l2348_bc727b0b5f_1
                            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = local_t2p_l2348_bc727b0b5f_1
                                    value_14 = value_13
                                    if math.isnan(value_14):
                                        value_14 = 0
                                    elif math.isinf(value_14):
                                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                    else:
                                        value_14 = int(value_14)
                                    value_15 = int(value_14) & ((1 << 64) - 1)
                                    if value_15 < 0 or value_15 >= len(value_12.cells):
                                        raise PortableFault(1, None)
                                    value_16 = value_12.cells[value_15].get()
                                    value_17 = local_t2p_l2347_7bbaf5969e_0.get()
                                    value_18 = value_16 != value_17
                                    if value_18:
                                        def value_19():
                                            nonlocal local_t2p_l2348_bc727b0b5f_1
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_19()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_20 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
                                            if value_20 is None:
                                                raise PortableFault(1, None)
                                            value_21 = value_20.get()
                                            value_22 = local_t2p_l2348_bc727b0b5f_1
                                            value_23 = value_22 + 1.0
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
                                            value_27 = value_26.encode('utf-16-le')
                                            def value_28(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_29 = value_28(value_27)
                                            local_t2p_l2349_f13839ddf0_29 = _roots.bind(_Cell(value_29))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_31 = _roots.keep(local_t2p_l2349_f13839ddf0_29)
                                        value_32 = value_31
                                    local_t2p_l2350_da6fda5d85_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_34 = _Vector([], 0)
                                            local_t2p_l2351_6554d40a5d_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l2351_6554d40a5d_34)
                                        value_37 = value_36
                                    local_t2p_l2352_17d3714f0e_37 = _roots.bind(_Cell(value_37))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l2353_543e622721_38 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l2354_660a0812e7_39 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l2355_3bb19a01d8_40 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_42 = local_t2p_l2355_3bb19a01d8_40
                                                value_43 = local_t2p_l2350_da6fda5d85_32.get()
                                                if value_43 is None:
                                                    raise PortableFault(1, None)
                                                value_44 = value_43.get()
                                                value_45 = len(value_44.cells)
                                                value_46 = int(value_45) & ((1 << 64) - 1)
                                                value_47 = float(value_46)
                                                value_48 = value_42 <= value_47
                                                value_49 = value_48
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_49:
                                                break
                                            try:
                                                def value_50():
                                                    nonlocal local_t2p_l2348_bc727b0b5f_1, local_t2p_l2353_543e622721_38, local_t2p_l2354_660a0812e7_39, local_t2p_l2355_3bb19a01d8_40
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l2355_3bb19a01d8_40
                                                        value_52 = local_t2p_l2350_da6fda5d85_32.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        if value_52 is None:
                                                            raise PortableFault(1, None)
                                                        value_53 = value_52.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = len(value_53.cells)
                                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                                        value_56 = float(value_55)
                                                        value_57 = value_51 < value_56
                                                        value_58 = value_57
                                                        if value_57:
                                                            value_59 = local_t2p_l2350_da6fda5d85_32.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l2355_3bb19a01d8_40
                                                            value_62 = value_61
                                                            if math.isnan(value_62):
                                                                value_62 = 0
                                                            elif math.isinf(value_62):
                                                                value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                                            else:
                                                                value_62 = int(value_62)
                                                            value_63 = int(value_62) & ((1 << 64) - 1)
                                                            if value_63 < 0 or value_63 >= len(value_60.cells):
                                                                raise PortableFault(1, None)
                                                            value_64 = value_60.cells[value_63].get()
                                                            value_65 = value_64 != 32.0
                                                            value_58 = value_65
                                                        if value_58:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l2354_660a0812e7_39
                                                                value_67 = value_66 * 36.0
                                                                value_68 = local_t2p_l2350_da6fda5d85_32.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = local_t2p_l2355_3bb19a01d8_40
                                                                value_71 = value_70
                                                                if math.isnan(value_71):
                                                                    value_71 = 0
                                                                elif math.isinf(value_71):
                                                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                                                else:
                                                                    value_71 = int(value_71)
                                                                value_72 = int(value_71) & ((1 << 64) - 1)
                                                                if value_72 < 0 or value_72 >= len(value_69.cells):
                                                                    raise PortableFault(1, None)
                                                                value_73 = value_69.cells[value_72].get()
                                                                value_74 = value_73 >= 97.0
                                                                if value_74:
                                                                    value_76 = local_t2p_l2350_da6fda5d85_32.get()
                                                                    _stmt_stack[-1].append(value_76)
                                                                    if value_76 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_77 = value_76.get()
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = local_t2p_l2355_3bb19a01d8_40
                                                                    value_79 = value_78
                                                                    if math.isnan(value_79):
                                                                        value_79 = 0
                                                                    elif math.isinf(value_79):
                                                                        value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                                                    else:
                                                                        value_79 = int(value_79)
                                                                    value_80 = int(value_79) & ((1 << 64) - 1)
                                                                    if value_80 < 0 or value_80 >= len(value_77.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_81 = value_77.cells[value_80].get()
                                                                    value_82 = value_81 - 87.0
                                                                    value_75 = value_82
                                                                else:
                                                                    value_83 = local_t2p_l2350_da6fda5d85_32.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = local_t2p_l2355_3bb19a01d8_40
                                                                    value_86 = value_85
                                                                    if math.isnan(value_86):
                                                                        value_86 = 0
                                                                    elif math.isinf(value_86):
                                                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                                                    else:
                                                                        value_86 = int(value_86)
                                                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                                                    if value_87 < 0 or value_87 >= len(value_84.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_88 = value_84.cells[value_87].get()
                                                                    value_89 = value_88 - 48.0
                                                                    value_75 = value_89
                                                                value_90 = value_67 + value_75
                                                                local_t2p_l2354_660a0812e7_39 = value_90
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    try:
                                                        value_91 = local_t2p_l2353_543e622721_38
                                                        value_92 = local_t2p_l2354_660a0812e7_39
                                                        value_93 = value_91 + value_92
                                                        local_t2p_l2353_543e622721_38 = value_93
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l2354_660a0812e7_39 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l2352_17d3714f0e_37.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l2352_17d3714f0e_37.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = len(value_97.cells)
                                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                                        value_100 = float(value_99)
                                                        if 2.0 == 0.0:
                                                            value_101 = float('nan')
                                                        else:
                                                            try:
                                                                value_101 = math.fmod(value_100, 2.0)
                                                            except ValueError:
                                                                value_101 = float('nan')
                                                        value_102 = value_101 == 0.0
                                                        if value_102:
                                                            value_104 = local_t2p_l2353_543e622721_38
                                                            value_103 = value_104
                                                        else:
                                                            value_105 = local_t2p_l2353_543e622721_38
                                                            value_106 = value_105 - 1.0
                                                            value_103 = value_106
                                                        value_107 = value_95.capacity
                                                        try:
                                                            value_95.cells.append(_Cell(value_103))
                                                            value_108 = len(value_95.cells)
                                                            value_95.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                                                            if value_95.capacity != value_107:
                                                                value_95.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_50()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_109():
                                                    nonlocal local_t2p_l2348_bc727b0b5f_1, local_t2p_l2353_543e622721_38, local_t2p_l2354_660a0812e7_39, local_t2p_l2355_3bb19a01d8_40
                                                    try:
                                                        value_110 = local_t2p_l2355_3bb19a01d8_40
                                                        value_111 = value_110 + 1.0
                                                        local_t2p_l2355_3bb19a01d8_40 = value_111
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_109()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_112 = local_t2p_l2352_17d3714f0e_37.get()
                                    _roots.operands[0].append(value_112)
                                    return value_112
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
                                value_113 = local_t2p_l2348_bc727b0b5f_1
                                value_114 = value_113 + 2.0
                                local_t2p_l2348_bc727b0b5f_1 = value_114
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
                        value_115 = _Vector([], 0)
                        local_t2p_l2356_53befdf30a_115 = _roots.bind(_Cell(value_115))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = _roots.keep(local_t2p_l2356_53befdf30a_115)
                    value_118 = value_117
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

_linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee = False
def fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state):
    "Generated function: fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee"
    global _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("String")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_4, value_7)
                            _stmt_stack[-1].append(value_8)
                            local_t2p_l2430_32489bd4f0_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l2430_32489bd4f0_8)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l2430_32489bd4f0_8
                            value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                            value_12 = value_11 == 7
                            if value_12:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l2430_32489bd4f0_8
                                    if value_13.tag != 7:
                                        raise PortableFault(1, None)
                                    value_14 = value_13._read(0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = value_17
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(False)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(False)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, value_16, value_20, value_21, value_22, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l2430_32489bd4f0_8
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("raw")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell("raw")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_30)
                                    def value_31():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_31()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0), (state, ))
                                    value_32 = _roots.keep(value_31())
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_29, value_30, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, value_28, value_35, value_36, value_37, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l2430_32489bd4f0_8
                                    if value_40.tag != 7:
                                        raise PortableFault(1, None)
                                    value_41 = value_40._read(0)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("fromCharCode")
                                    _stmt_stack[-1].append(value_43)
                                    def value_44():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_44()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1), (state, ))
                                    value_45 = _roots.keep(value_44())
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_42, value_43, value_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l2430_32489bd4f0_8
                                    if value_48.tag != 7:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("fromCodePoint")
                                    _stmt_stack[-1].append(value_51)
                                    def value_52():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_52()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501), (state, ))
                                    value_53 = _roots.keep(value_52())
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_50, value_51, value_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l2430_32489bd4f0_8
                                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(True)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_57, value_58, value_61, value_62, value_63, value_64)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_66 = local_t2p_l2430_32489bd4f0_8
                            value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                            value_68 = value_67 == 7
                            if value_68:
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l2430_32489bd4f0_8
                                    if value_69.tag != 7:
                                        raise PortableFault(1, None)
                                    value_70 = value_69._read(0)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("String")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_71, value_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_74 = local_t2p_l2430_32489bd4f0_8
                            value_75 = _storage._copy_722c8d56560652(value_74, False)
                            state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.value, value_75)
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
                value_76 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.get()
                value_77 = _storage._copy_722c8d56560652(value_76, False)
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

_linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5 = False
def fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, local_t2p_l2710_67b7d7cf94_0, local_t2p_l2711_8a6a3db1e7_1, local_t2p_l2712_173d379e21_2, local_t2p_l2713_4d73d1a0a8_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5"
    global _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5 = True
    with state._heap.frame(state, (local_t2p_l2710_67b7d7cf94_0, local_t2p_l2711_8a6a3db1e7_1, local_t2p_l2712_173d379e21_2, local_t2p_l2713_4d73d1a0a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l2710_67b7d7cf94_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l2714_5f09b40455_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l2712_173d379e21_2.get()
                local_t2p_l2715_8533fecfc4_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2711_8a6a3db1e7_1.get()
                value_12 = local_t2p_l2715_8533fecfc4_9
                value_13 = value_11 == value_12
                if value_13:
                    try:
                        value_14 = local_t2p_l2715_8533fecfc4_9
                        value_15 = value_14 + 1.0
                        local_t2p_l2715_8533fecfc4_9 = value_15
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
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_16 = local_t2p_l2715_8533fecfc4_9
                            value_17 = local_t2p_l2713_4d73d1a0a8_3.get()
                            value_18 = value_16 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l2711_8a6a3db1e7_1.get()
                                    local_t2p_l2716_054f26c0c1_20 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_22 = local_t2p_l2715_8533fecfc4_9
                                    local_t2p_l2717_54581630c9_22 = value_22
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_24 = local_t2p_l2714_5f09b40455_7.get()
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l2715_8533fecfc4_9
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
                                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                                    local_t2p_l2718_f163cd2b53_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_32 = local_t2p_l2716_054f26c0c1_20
                                            value_33 = local_t2p_l2717_54581630c9_22
                                            value_34 = value_32 < value_33
                                            value_35 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_35:
                                            break
                                        try:
                                            def value_36():
                                                nonlocal local_t2p_l2715_8533fecfc4_9, local_t2p_l2716_054f26c0c1_20, local_t2p_l2717_54581630c9_22
                                                _stmt_stack.append([])
                                                try:
                                                    value_37 = local_t2p_l2716_054f26c0c1_20
                                                    value_38 = local_t2p_l2717_54581630c9_22
                                                    value_39 = local_t2p_l2716_054f26c0c1_20
                                                    value_40 = value_38 - value_39
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, value_41)
                                                    value_43 = value_37 + value_42
                                                    local_t2p_l2719_2e5d3ec7e6_43 = value_43
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_45 = local_t2p_l2710_67b7d7cf94_0.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = local_t2p_l2718_f163cd2b53_30.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l2714_5f09b40455_7.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l2719_2e5d3ec7e6_43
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
                                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_46, value_49, value_57)
                                                    value_59 = value_58 < 0.0
                                                    if value_59:
                                                        try:
                                                            value_60 = local_t2p_l2719_2e5d3ec7e6_43
                                                            local_t2p_l2717_54581630c9_22 = value_60
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        try:
                                                            value_61 = local_t2p_l2719_2e5d3ec7e6_43
                                                            value_62 = value_61 + 1.0
                                                            local_t2p_l2716_054f26c0c1_20 = value_62
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                            value_36()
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
                                    try:
                                        value_63 = local_t2p_l2715_8533fecfc4_9
                                        local_t2p_l2720_85a5ab0bdf_63 = value_63
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_65 = local_t2p_l2720_85a5ab0bdf_63
                                                value_66 = local_t2p_l2716_054f26c0c1_20
                                                value_67 = value_65 > value_66
                                                value_68 = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_68:
                                                break
                                            try:
                                                def value_69():
                                                    nonlocal local_t2p_l2715_8533fecfc4_9, local_t2p_l2716_054f26c0c1_20, local_t2p_l2717_54581630c9_22, local_t2p_l2720_85a5ab0bdf_63
                                                    try:
                                                        value_70 = None
                                                        try:
                                                            value_72 = local_t2p_l2714_5f09b40455_7.get()
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            value_71 = value_73
                                                        except PortableFault as value_74:
                                                            value_70 = value_74
                                                            value_71 = None
                                                        value_75 = local_t2p_l2720_85a5ab0bdf_63
                                                        value_76 = value_75
                                                        if math.isnan(value_76):
                                                            value_76 = 0
                                                        elif math.isinf(value_76):
                                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                                        else:
                                                            value_76 = int(value_76)
                                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                                        value_78 = local_t2p_l2714_5f09b40455_7.get()
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        value_80 = local_t2p_l2720_85a5ab0bdf_63
                                                        value_81 = value_80 - 1.0
                                                        value_82 = value_81
                                                        if math.isnan(value_82):
                                                            value_82 = 0
                                                        elif math.isinf(value_82):
                                                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                        else:
                                                            value_82 = int(value_82)
                                                        value_83 = int(value_82) & ((1 << 64) - 1)
                                                        if value_83 < 0 or value_83 >= len(value_79.cells):
                                                            raise PortableFault(1, None)
                                                        value_84 = value_79.cells[value_83].get()
                                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                        if value_70 is not None:
                                                            raise value_70
                                                        if value_77 < 0 or value_77 >= len(value_71.cells):
                                                            raise PortableFault(1, None)
                                                        value_71.cells[value_77].value = _storage._store_722c8d56560652(value_71.cells[value_77].value, value_85)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_69()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l2715_8533fecfc4_9, local_t2p_l2716_054f26c0c1_20, local_t2p_l2717_54581630c9_22, local_t2p_l2720_85a5ab0bdf_63
                                                    try:
                                                        value_87 = local_t2p_l2720_85a5ab0bdf_63
                                                        value_88 = value_87 - 1.0
                                                        local_t2p_l2720_85a5ab0bdf_63 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_89 = None
                                    try:
                                        value_91 = local_t2p_l2714_5f09b40455_7.get()
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        value_90 = value_92
                                    except PortableFault as value_93:
                                        value_89 = value_93
                                        value_90 = None
                                    value_94 = local_t2p_l2716_054f26c0c1_20
                                    value_95 = value_94
                                    if math.isnan(value_95):
                                        value_95 = 0
                                    elif math.isinf(value_95):
                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                    else:
                                        value_95 = int(value_95)
                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                    value_97 = local_t2p_l2718_f163cd2b53_30.get()
                                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                                    if value_89 is not None:
                                        raise value_89
                                    if value_96 < 0 or value_96 >= len(value_90.cells):
                                        raise PortableFault(1, None)
                                    value_90.cells[value_96].value = _storage._store_722c8d56560652(value_90.cells[value_96].value, value_98)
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
                                value_99 = local_t2p_l2715_8533fecfc4_9
                                value_100 = value_99 + 1.0
                                local_t2p_l2715_8533fecfc4_9 = value_100
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, local_t2p_l2947_2304b6e4e7_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c"
    with state._heap.frame(state, (local_t2p_l2947_2304b6e4e7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2947_2304b6e4e7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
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
            try:
                value_5 = local_t2p_l2947_2304b6e4e7_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                local_t2p_l2948_3345584bce_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2948_3345584bce_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2948_3345584bce_9
                value_12 = _storage._read_tag_bd2038ed2e069f(value_11, None)
                value_13 = value_12 == 0
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l2948_3345584bce_9
                    value_16 = _storage._read_tag_bd2038ed2e069f(value_15, None)
                    value_17 = value_16 == 1
                    value_14 = value_17
                value_18 = value_14
                if not value_14:
                    value_19 = local_t2p_l2948_3345584bce_9
                    value_20 = _storage._read_tag_bd2038ed2e069f(value_19, None)
                    value_21 = value_20 == 5
                    value_18 = value_21
                value_22 = value_18
                if not value_18:
                    value_23 = local_t2p_l2948_3345584bce_9
                    value_24 = _storage._read_tag_bd2038ed2e069f(value_23, None)
                    value_25 = value_24 == 4
                    value_22 = value_25
                value_26 = value_22
                if not value_22:
                    value_27 = local_t2p_l2948_3345584bce_9
                    value_28 = _storage._read_tag_bd2038ed2e069f(value_27, None)
                    value_29 = value_28 == 6
                    value_26 = value_29
                value_30 = value_26
                if not value_26:
                    value_31 = local_t2p_l2948_3345584bce_9
                    value_32 = _storage._read_tag_bd2038ed2e069f(value_31, None)
                    value_33 = value_32 == 7
                    value_30 = value_33
                value_34 = value_30
                if not value_30:
                    value_35 = local_t2p_l2948_3345584bce_9
                    value_36 = _storage._read_tag_bd2038ed2e069f(value_35, None)
                    value_37 = value_36 == 9
                    value_34 = value_37
                value_38 = value_34
                if not value_34:
                    value_39 = local_t2p_l2948_3345584bce_9
                    value_40 = _storage._read_tag_bd2038ed2e069f(value_39, None)
                    value_41 = value_40 == 10
                    value_38 = value_41
                value_42 = value_38
                if not value_38:
                    value_43 = local_t2p_l2948_3345584bce_9
                    value_44 = _storage._read_tag_bd2038ed2e069f(value_43, None)
                    value_45 = value_44 == 11
                    value_42 = value_45
                value_46 = value_42
                if not value_42:
                    value_47 = local_t2p_l2948_3345584bce_9
                    value_48 = _storage._read_tag_bd2038ed2e069f(value_47, None)
                    value_49 = value_48 == 8
                    value_46 = value_49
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

_linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a = False
def fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a(state, local_t2p_l3034_9f4bb6f805_0, local_t2p_l3035_32874fe6b3_1, local_t2p_l3036_ba51f21126_2, local_t2p_l3037_3ccd2fb82a_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a"
    global _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a = True
    with state._heap.frame(state, (local_t2p_l3034_9f4bb6f805_0, local_t2p_l3035_32874fe6b3_1, local_t2p_l3036_ba51f21126_2, local_t2p_l3037_3ccd2fb82a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3034_9f4bb6f805_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3035_32874fe6b3_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3036_ba51f21126_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3037_3ccd2fb82a_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_7, value_10, value_13, value_16, value_17)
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

_linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba = False
def fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, local_t2p_l3196_207b7dbd25_0, local_t2p_l3197_f2851362a1_1):
    "Generated function: fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba"
    global _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba = True
    with state._heap.frame(state, (local_t2p_l3196_207b7dbd25_0, local_t2p_l3197_f2851362a1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3196_207b7dbd25_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Function.prototype.toString requires that 'this' be a Function")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6)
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
            try:
                value_8 = local_t2p_l3196_207b7dbd25_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                value_12 = _storage._copy_bd2038ed2e069f(value_11, False)
                local_t2p_l3198_29602ec731_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3198_29602ec731_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3198_29602ec731_12
                value_15 = _storage._read_tag_bd2038ed2e069f(value_14, _roots.operands[-1])
                value_16 = value_15 == 1
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l3198_29602ec731_12
                    if value_18.tag != 1:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                    value_17 = value_21
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_22 = "function () { [native code] }"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3198_29602ec731_12
                value_25 = _storage._read_tag_bd2038ed2e069f(value_24, _roots.operands[-1])
                value_26 = value_25 == 6
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = "function () { [native code] }"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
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
                value_29 = local_t2p_l3198_29602ec731_12
                value_30 = _storage._read_tag_bd2038ed2e069f(value_29, _roots.operands[-1])
                value_31 = value_30 == 5
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l3198_29602ec731_12
                        if value_32.tag != 5:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(3)
                        value_34 = value_33 == ""
                        if value_34:
                            _stmt_stack.append([])
                            try:
                                value_35 = _Cell("t2p: TypeScript callable text needs original runtime transform evidence")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35)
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
                    try:
                        value_37 = local_t2p_l3198_29602ec731_12
                        if value_37.tag != 5:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(3)
                        value_39 = value_38
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _roots.operands[0].append(value_40)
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
                value_41 = local_t2p_l3198_29602ec731_12
                value_42 = _storage._read_tag_bd2038ed2e069f(value_41, _roots.operands[-1])
                value_43 = value_42 == 9
                if value_43:
                    try:
                        value_44 = local_t2p_l3198_29602ec731_12
                        if value_44.tag != 9:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
                        value_46 = value_45 + "() { [native code] }"
                        value_47 = "function " + value_46
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l3198_29602ec731_12
                value_51 = _storage._read_tag_bd2038ed2e069f(value_50, _roots.operands[-1])
                value_52 = value_51 == 10
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l3198_29602ec731_12
                        if value_53.tag != 10:
                            raise PortableFault(1, None)
                        value_54 = value_53._read(3)
                        value_55 = value_54 == ""
                        if value_55:
                            value_57 = local_t2p_l3198_29602ec731_12
                            if value_57.tag != 10:
                                raise PortableFault(1, None)
                            value_58 = value_57._read(0)
                            value_59 = value_58 + "() { [native code] }"
                            value_60 = "function " + value_59
                            value_56 = value_60
                        else:
                            value_61 = local_t2p_l3198_29602ec731_12
                            if value_61.tag != 10:
                                raise PortableFault(1, None)
                            value_62 = value_61._read(3)
                            value_56 = value_62
                        value_63 = value_56
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        _roots.operands[0].append(value_64)
                        return value_64
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_65 = local_t2p_l3198_29602ec731_12
                value_66 = _storage._read_tag_bd2038ed2e069f(value_65, _roots.operands[-1])
                value_67 = value_66 == 8
                if value_67:
                    try:
                        value_68 = local_t2p_l3198_29602ec731_12
                        if value_68.tag != 8:
                            raise PortableFault(1, None)
                        value_69 = value_68._read(0)
                        value_70 = value_69 + "() { [native code] }"
                        value_71 = "function " + value_70
                        value_72 = value_71
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _roots.operands[0].append(value_73)
                        return value_73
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
                value_74 = local_t2p_l3198_29602ec731_12
                value_75 = _storage._read_tag_bd2038ed2e069f(value_74, _roots.operands[-1])
                value_76 = value_75 == 11
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l3196_207b7dbd25_0.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                    _stmt_stack[-1].append(value_79)
                    value_80 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _storage._copy_722c8d56560652(value_80, False)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _storage._equal_722c8d56560652(value_79, value_81)
                    value_83 = value_82
                    if not value_82:
                        value_84 = local_t2p_l3196_207b7dbd25_0.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        _stmt_stack[-1].append(value_85)
                        value_86 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _storage._equal_722c8d56560652(value_85, value_87)
                        value_83 = value_88
                    value_77 = value_83
                if value_77:
                    try:
                        value_89 = local_t2p_l3198_29602ec731_12
                        if value_89.tag != 11:
                            raise PortableFault(1, None)
                        value_90 = value_89._read(0)
                        value_91 = value_90 + "() { [native code] }"
                        value_92 = "function " + value_91
                        value_93 = value_92
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _roots.operands[0].append(value_94)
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
                value_95 = local_t2p_l3198_29602ec731_12
                value_96 = _storage._read_tag_bd2038ed2e069f(value_95, _roots.operands[-1])
                value_97 = value_96 == 4
                value_98 = value_97
                if not value_97:
                    value_99 = local_t2p_l3198_29602ec731_12
                    value_100 = _storage._read_tag_bd2038ed2e069f(value_99, _roots.operands[-1])
                    value_101 = value_100 == 7
                    value_98 = value_101
                value_102 = value_98
                if not value_98:
                    value_103 = local_t2p_l3198_29602ec731_12
                    value_104 = _storage._read_tag_bd2038ed2e069f(value_103, _roots.operands[-1])
                    value_105 = value_104 == 11
                    value_102 = value_105
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_106 = _Cell("t2p: Function.prototype.toString needs the original source text")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_106)
                        _stmt_stack[-1].append(value_107)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_108 = _Cell("Function.prototype.toString requires that 'this' be a Function")
                _stmt_stack[-1].append(value_108)
                value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_108)
                _stmt_stack[-1].append(value_109)
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = False
def fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("apply")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("apply")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(2.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d = False
def fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d = True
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
                value_3 = _Cell("padStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da = False
def fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c = False
def fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c = True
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
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6 = False
def fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe = False
def fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b.get()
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
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887 = False
def fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887"
    global _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("WeakRef")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l3335_fc2ee58157_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l3335_fc2ee58157_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_12 = local_t2p_l3335_fc2ee58157_10
                            value_13 = _storage._copy_722c8d56560652(value_12, False)
                            state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.value, value_13)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3335_fc2ee58157_10
                            value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3335_fc2ee58157_10
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("length")
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = 1.0
                                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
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
                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_19, value_20, value_23, value_24, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_28 = local_t2p_l3335_fc2ee58157_10
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("prototype")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            local_t2p_l3336_39d487ea1c_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l3336_39d487ea1c_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l3336_39d487ea1c_32
                            value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                            value_36 = value_35 == 7
                            if value_36:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l3336_39d487ea1c_32
                                    if value_37.tag != 7:
                                        raise PortableFault(1, None)
                                    value_38 = value_37._read(0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("deref")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("deref")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_42)
                                    def value_43():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_43()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30), (state, ))
                                    value_44 = _roots.keep(value_43())
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_41, value_42, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(True)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, value_40, value_47, value_48, value_49, value_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l3336_39d487ea1c_32
                                    if value_52.tag != 7:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = "WeakRef"
                                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                    _stmt_stack[-1].append(value_59)
                                    state._heap.poll()
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_54, value_57, value_60, value_61, value_62, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_65 = state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.get()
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

_linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac = False
def fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac(state, local_t2p_l3358_55690b623f_0, local_t2p_l3359_d84bfcad38_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac"
    global _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac = True
    with state._heap.frame(state, (local_t2p_l3358_55690b623f_0, local_t2p_l3359_d84bfcad38_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3358_55690b623f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3359_d84bfcad38_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb = False
def fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb"
    global _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.value, value_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_6 = state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.get()
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11 = False
def fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11"
    global _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.value, value_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_6 = state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.get()
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6 = False
def fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1):
    "Generated function: fn_t2p_rt_core_ts_mapData_306335____41116f78a6"
    global _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6 = True
    with state._heap.frame(state, (local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3440_f3d3d34c4e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l3440_f3d3d34c4e_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                            local_t2p_l3442_1323d90cc9_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l3442_1323d90cc9_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l3442_1323d90cc9_10
                            value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                            value_14 = value_13 == 17
                            if value_14:
                                try:
                                    value_15 = local_t2p_l3442_1323d90cc9_10
                                    if value_15.tag != 17:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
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
                value_17 = local_t2p_l3441_0678027da0_1.get()
                value_18 = value_17 + " called on incompatible receiver"
                value_19 = "Method Map.prototype." + value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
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
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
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

_linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd = False
def fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd(state, local_t2p_l3473_7292f3eb38_0, local_t2p_l3474_a584154a04_1):
    "Generated function: fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd"
    global _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd = True
    with state._heap.frame(state, (local_t2p_l3473_7292f3eb38_0, local_t2p_l3474_a584154a04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3473_7292f3eb38_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l3473_7292f3eb38_0.get()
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
                local_t2p_l3475_2c9769854e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3475_2c9769854e_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_12 = local_t2p_l3473_7292f3eb38_0.get()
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
                value_16 = local_t2p_l3475_2c9769854e_8
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (value_17,))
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
                value_19 = local_t2p_l3473_7292f3eb38_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3474_a584154a04_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d = False
def fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, local_t2p_l3527_7d4eef1602_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d"
    global _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d = True
    with state._heap.frame(state, (local_t2p_l3527_7d4eef1602_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l3528_9cb06596b3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l3528_9cb06596b3_2)
                    value_5 = value_4
                local_t2p_l3529_5a998bea3f_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l3530_97c4372161_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l3530_97c4372161_7)
                    value_10 = value_9
                local_t2p_l3531_6901c8c4f6_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l3527_7d4eef1602_0.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3532_2f2c2e7d45_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3527_7d4eef1602_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 3
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = value_18
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = value_24
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3532_2f2c2e7d45_13.value = _storage._store_722c8d56560652(local_t2p_l3532_2f2c2e7d45_13.value, value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_27 = local_t2p_l3527_7d4eef1602_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 2
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = value_30
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = value_36
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l3532_2f2c2e7d45_13.value = _storage._store_722c8d56560652(local_t2p_l3532_2f2c2e7d45_13.value, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_39 = local_t2p_l3532_2f2c2e7d45_13.get()
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                local_t2p_l3533_c798d17733_40 = _roots.bind(_Cell(value_40))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_42 = local_t2p_l3533_c798d17733_40.get()
                        value_43 = _storage._read_tag_722c8d56560652(value_42, None)
                        value_44 = value_43 == 7
                        value_45 = value_44
                        if not value_44:
                            value_46 = local_t2p_l3533_c798d17733_40.get()
                            value_47 = _storage._read_tag_722c8d56560652(value_46, None)
                            value_48 = value_47 == 4
                            value_45 = value_48
                        value_49 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_49:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l3533_c798d17733_40.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                                value_52 = value_51 == 7
                                value_53 = value_52
                                if value_52:
                                    value_54 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54.tag != 7:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._read(0)
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _storage._read_tag_bd2038ed2e069f(value_57, _roots.operands[-1])
                                    value_59 = value_58 == 1
                                    value_53 = value_59
                                if value_53:
                                    _stmt_stack.append([])
                                    try:
                                        value_60 = _Cell("t2p: Proxy for-in enumeration needs its native enumeration profile")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_60)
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_62 = local_t2p_l3533_c798d17733_40.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _storage._read_tag_722c8d56560652(value_62, _roots.operands[-1])
                                value_64 = value_63 == 7
                                value_65 = value_64
                                if value_64:
                                    value_66 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_66)
                                    if value_66.tag != 7:
                                        raise PortableFault(1, None)
                                    value_67 = value_66._read(0)
                                    _stmt_stack[-1].append(value_67)
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _storage._read_tag_bd2038ed2e069f(value_69, _roots.operands[-1])
                                    value_71 = value_70 == 0
                                    value_65 = value_71
                                value_72 = value_65
                                if value_65:
                                    value_73 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_73)
                                    if value_73.tag != 7:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = (value_75._fields[11].get() if value_75._addressed & (1 << 11) else value_75._fields[11])
                                    value_77 = value_76 == ""
                                    value_72 = value_77
                                value_78 = value_72
                                if value_72:
                                    value_79 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_79)
                                    if value_79.tag != 7:
                                        raise PortableFault(1, None)
                                    value_80 = value_79._read(0)
                                    _stmt_stack[-1].append(value_80)
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                    value_83 = value_82 == ""
                                    value_78 = value_83
                                value_84 = value_78
                                if value_78:
                                    value_85 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_85)
                                    if value_85.tag != 7:
                                        raise PortableFault(1, None)
                                    value_86 = value_85._read(0)
                                    _stmt_stack[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _storage._read_tag_722c8d56560652(value_88, _roots.operands[-1])
                                    value_90 = value_89 == 1
                                    value_84 = value_90
                                if value_84:
                                    try:
                                        local_t2p_l3534_16c797a44f_90 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_92():
                                            nonlocal local_t2p_l3534_16c797a44f_90
                                            try:
                                                local_t2p_l3535_8cdb4e2d8a_92 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_94 = local_t2p_l3535_8cdb4e2d8a_92
                                                        value_95 = local_t2p_l3533_c798d17733_40.get()
                                                        if value_95.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95._read(0)
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        value_100 = len(value_99.cells)
                                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                                        value_102 = float(value_101)
                                                        value_103 = value_94 < value_102
                                                        value_104 = value_103
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_104:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_105 = local_t2p_l3533_c798d17733_40.get()
                                                                if value_105.tag != 7:
                                                                    raise PortableFault(1, None)
                                                                value_106 = value_105._read(0)
                                                                if value_106 is None:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106.get()
                                                                value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                                                                if value_108 is None:
                                                                    raise PortableFault(1, None)
                                                                value_109 = value_108.get()
                                                                value_110 = local_t2p_l3535_8cdb4e2d8a_92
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
                                                                local_t2p_l3536_e96ab14ec1_113 = value_113
                                                                _roots.scopes[-1].append(local_t2p_l3536_e96ab14ec1_113)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_115 = local_t2p_l3536_e96ab14ec1_113
                                                                if value_115 is None:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = (value_116._fields[5].get() if value_116._addressed & (1 << 5) else value_116._fields[5])
                                                                value_118 = value_117
                                                                if value_117:
                                                                    value_119 = local_t2p_l3536_e96ab14ec1_113
                                                                    if value_119 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_120 = value_119.get()
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                                                                    _stmt_stack[-1].append(value_121)
                                                                    value_122 = _storage._read_tag_722c8d56560652(value_121, _roots.operands[-1])
                                                                    value_123 = value_122 == 4
                                                                    value_118 = value_123
                                                                if value_118:
                                                                    try:
                                                                        local_t2p_l3534_16c797a44f_90 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_124 = local_t2p_l3535_8cdb4e2d8a_92
                                                            value_125 = value_124 + 1.0
                                                            local_t2p_l3535_8cdb4e2d8a_92 = value_125
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_92()
                                    _stmt_stack.append([])
                                    try:
                                        value_126 = local_t2p_l3534_16c797a44f_90
                                        value_127 = not (value_126)
                                        if value_127:
                                            def value_128():
                                                nonlocal local_t2p_l3534_16c797a44f_90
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
                                            value_128()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_129 = local_t2p_l3533_c798d17733_40.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = _storage._read_tag_722c8d56560652(value_129, _roots.operands[-1])
                                value_131 = value_130 == 7
                                value_132 = value_131
                                if value_131:
                                    value_133 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_133)
                                    if value_133.tag != 7:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    _stmt_stack[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = (value_135._fields[6].get() if value_135._addressed & (1 << 6) else value_135._fields[6])
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _storage._read_tag_bd2038ed2e069f(value_136, _roots.operands[-1])
                                    value_138 = value_137 == 0
                                    value_132 = value_138
                                value_139 = value_132
                                if value_132:
                                    value_140 = local_t2p_l3533_c798d17733_40.get()
                                    _stmt_stack[-1].append(value_140)
                                    if value_140.tag != 7:
                                        raise PortableFault(1, None)
                                    value_141 = value_140._read(0)
                                    _stmt_stack[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = (value_142._fields[11].get() if value_142._addressed & (1 << 11) else value_142._fields[11])
                                    value_144 = value_143 == ""
                                    value_139 = value_144
                                if value_139:
                                    _stmt_stack.append([])
                                    try:
                                        value_145 = local_t2p_l3533_c798d17733_40.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _storage._copy_722c8d56560652(value_145, False)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l3531_6901c8c4f6_10.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l3529_5a998bea3f_5.get()
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad(state, value_147, value_149, value_151)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_153 = local_t2p_l3533_c798d17733_40.get()
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _storage._copy_722c8d56560652(value_153, False)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_155)
                                        _stmt_stack[-1].append(value_156)
                                        local_t2p_l3533_c798d17733_40.value = _storage._store_722c8d56560652(local_t2p_l3533_c798d17733_40.value, value_156)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_157 = local_t2p_l3533_c798d17733_40.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = _storage._copy_722c8d56560652(value_157, False)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(False)
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_159, value_160)
                                _stmt_stack[-1].append(value_161)
                                local_t2p_l3537_4de6216c0f_161 = _roots.bind(_Cell(value_161))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l3538_4638d073dd_162 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_164 = local_t2p_l3538_4638d073dd_162
                                            value_165 = local_t2p_l3537_4de6216c0f_161.get()
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165.get()
                                            value_167 = len(value_166.cells)
                                            value_168 = int(value_167) & ((1 << 64) - 1)
                                            value_169 = float(value_168)
                                            value_170 = value_164 < value_169
                                            value_171 = value_170
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_171:
                                            break
                                        try:
                                            def value_172():
                                                nonlocal local_t2p_l3538_4638d073dd_162
                                                try:
                                                    value_173 = local_t2p_l3537_4de6216c0f_161.get()
                                                    if value_173 is None:
                                                        raise PortableFault(1, None)
                                                    value_174 = value_173.get()
                                                    value_175 = local_t2p_l3538_4638d073dd_162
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
                                                    local_t2p_l3539_4b049d8197_178 = value_178
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_180 = local_t2p_l3531_6901c8c4f6_10.get()
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = _Cell(value_180)
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = local_t2p_l3539_4b049d8197_178
                                                    value_183 = _Cell(value_182)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_181, value_183)
                                                    value_185 = not (value_184)
                                                    if value_185:
                                                        with _roots.heap.statement_context:
                                                            value_186 = local_t2p_l3531_6901c8c4f6_10.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            if value_186 is None:
                                                                raise PortableFault(1, None)
                                                            value_187 = value_186.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = local_t2p_l3539_4b049d8197_178
                                                            value_189 = value_187.capacity
                                                            try:
                                                                value_187.cells.append(_Cell(value_188))
                                                                value_190 = len(value_187.cells)
                                                                value_187.capacity = value_189 if value_190 <= value_189 else max(value_190, max(1, value_189 * 2))
                                                                if value_187.capacity != value_189:
                                                                    value_187.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_191 = local_t2p_l3533_c798d17733_40.get()
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = _storage._copy_722c8d56560652(value_191, False)
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = _Cell(value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = local_t2p_l3539_4b049d8197_178
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = _Cell(True)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_193, value_195, value_196)
                                                            if value_197:
                                                                with _roots.heap.statement_context:
                                                                    value_198 = local_t2p_l3529_5a998bea3f_5.get()
                                                                    _stmt_stack[-1].append(value_198)
                                                                    if value_198 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_199 = value_198.get()
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = local_t2p_l3539_4b049d8197_178
                                                                    value_201 = value_199.capacity
                                                                    try:
                                                                        value_199.cells.append(_Cell(value_200))
                                                                        value_202 = len(value_199.cells)
                                                                        value_199.capacity = value_201 if value_202 <= value_201 else max(value_202, max(1, value_201 * 2))
                                                                        if value_199.capacity != value_201:
                                                                            value_199.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                            value_172()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_203():
                                                nonlocal local_t2p_l3538_4638d073dd_162
                                                try:
                                                    value_204 = local_t2p_l3538_4638d073dd_162
                                                    value_205 = value_204 + 1.0
                                                    local_t2p_l3538_4638d073dd_162 = value_205
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_203()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l3533_c798d17733_40.get()
                                _stmt_stack[-1].append(value_206)
                                value_207 = _storage._copy_722c8d56560652(value_206, False)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l3533_c798d17733_40.value = _storage._store_722c8d56560652(local_t2p_l3533_c798d17733_40.value, value_209)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l3532_2f2c2e7d45_13.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _storage._copy_722c8d56560652(value_212, False)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l3529_5a998bea3f_5.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_215)
                        state._heap.poll()
                        value_216 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(value_213, value_214, 0.0, value_215))
                        local_t2p_l3540_d838e5a9ca_216 = _roots.bind(_Cell(value_216))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = _roots.keep(local_t2p_l3540_d838e5a9ca_216)
                    value_219 = value_218
                value_220 = value_219
                _stmt_stack[-1].append(value_220)
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (value_220,))
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_211, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = value_223
                _stmt_stack[-1].append(value_224)
                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_224,))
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

_linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad = False
def fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad(state, local_t2p_l3541_d0822df176_0, local_t2p_l3542_fcfa1af462_1, local_t2p_l3543_ede67e72dd_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad"
    global _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad = True
    with state._heap.frame(state, (local_t2p_l3541_d0822df176_0, local_t2p_l3542_fcfa1af462_1, local_t2p_l3543_ede67e72dd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3541_d0822df176_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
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
                        value_7 = _Vector([], 0)
                        local_t2p_l3544_2be246cb3f_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l3544_2be246cb3f_7)
                    value_10 = value_9
                local_t2p_l3545_d4b5320335_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = _Vector([], 0)
                        local_t2p_l3546_2874e08891_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l3546_2874e08891_12)
                    value_15 = value_14
                local_t2p_l3547_e330ba1c89_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = _Vector([], 0)
                        local_t2p_l3548_d73aa34c1f_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l3548_d73aa34c1f_17)
                    value_20 = value_19
                local_t2p_l3549_ce3a1af4fc_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = local_t2p_l3541_d0822df176_0.get()
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = value_22._read(0)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                local_t2p_l3550_609913fe4d_25 = value_25
                _roots.scopes[-1].append(local_t2p_l3550_609913fe4d_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3551_4f9f5f909a_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l3551_4f9f5f909a_26
                            value_29 = local_t2p_l3550_609913fe4d_25
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_28 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l3550_609913fe4d_25
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = local_t2p_l3551_4f9f5f909a_26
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
                                    local_t2p_l3552_4dad09ffde_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_43 = local_t2p_l3552_4dad09ffde_41.get()
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    local_t2p_l3553_e54d6aaa1b_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l3553_e54d6aaa1b_46.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                                    value_50 = value_49 != 4
                                    if value_50:
                                        def value_51():
                                            nonlocal local_t2p_l3551_4f9f5f909a_26
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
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
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l3553_e54d6aaa1b_46.get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_52.tag != 4:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_54)
                                    local_t2p_l3554_884b109c2d_55 = value_55
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_57 = local_t2p_l3554_884b109c2d_55
                                    value_58 = value_57 < 0.0
                                    if value_58:
                                        def value_59():
                                            nonlocal local_t2p_l3551_4f9f5f909a_26, local_t2p_l3554_884b109c2d_55
                                            with _roots.heap.statement_context:
                                                value_60 = local_t2p_l3549_ce3a1af4fc_20.get()
                                                _stmt_stack[-1].append(value_60)
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = local_t2p_l3552_4dad09ffde_41.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = value_61.capacity
                                                try:
                                                    value_61.cells.append(_Cell(value_62))
                                                    value_64 = len(value_61.cells)
                                                    value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                    if value_61.capacity != value_63:
                                                        value_61.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_59()
                                    else:
                                        def value_65():
                                            nonlocal local_t2p_l3551_4f9f5f909a_26, local_t2p_l3554_884b109c2d_55
                                            try:
                                                value_66 = local_t2p_l3547_e330ba1c89_15.get()
                                                if value_66 is None:
                                                    raise PortableFault(1, None)
                                                value_67 = value_66.get()
                                                value_68 = len(value_67.cells)
                                                value_69 = int(value_68) & ((1 << 64) - 1)
                                                value_70 = float(value_69)
                                                local_t2p_l3555_e1c9dee67b_70 = value_70
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_72 = local_t2p_l3555_e1c9dee67b_70
                                                        value_73 = value_72 > 0.0
                                                        value_74 = value_73
                                                        if value_73:
                                                            value_75 = local_t2p_l3547_e330ba1c89_15.get()
                                                            if value_75 is None:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_75.get()
                                                            value_77 = local_t2p_l3555_e1c9dee67b_70
                                                            value_78 = value_77 - 1.0
                                                            value_79 = value_78
                                                            if math.isnan(value_79):
                                                                value_79 = 0
                                                            elif math.isinf(value_79):
                                                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                                            else:
                                                                value_79 = int(value_79)
                                                            value_80 = int(value_79) & ((1 << 64) - 1)
                                                            if value_80 < 0 or value_80 >= len(value_76.cells):
                                                                raise PortableFault(1, None)
                                                            value_81 = value_76.cells[value_80].get()
                                                            value_82 = local_t2p_l3554_884b109c2d_55
                                                            value_83 = value_81 > value_82
                                                            value_74 = value_83
                                                        value_84 = value_74
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_84:
                                                        break
                                                    try:
                                                        try:
                                                            value_85 = local_t2p_l3555_e1c9dee67b_70
                                                            value_86 = value_85 - 1.0
                                                            local_t2p_l3555_e1c9dee67b_70 = value_86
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
                                                value_87 = local_t2p_l3545_d4b5320335_10.get()
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l3547_e330ba1c89_15.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = local_t2p_l3555_e1c9dee67b_70
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = local_t2p_l3553_e54d6aaa1b_46.get()
                                                _stmt_stack[-1].append(value_93)
                                                if value_93.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_94 = value_93._read(0)
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = local_t2p_l3554_884b109c2d_55
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_88, value_90, value_92, value_95, value_97)
                                            except (_Return, _Thrown) as _stmt_error:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_99 = local_t2p_l3551_4f9f5f909a_26
                                value_100 = value_99 + 1.0
                                local_t2p_l3551_4f9f5f909a_26 = value_100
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
                    local_t2p_l3556_609aa072bd_100 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_102 = local_t2p_l3556_609aa072bd_100
                            value_103 = local_t2p_l3545_d4b5320335_10.get()
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103.get()
                            value_105 = len(value_104.cells)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            value_107 = float(value_106)
                            value_108 = value_102 < value_107
                            value_109 = value_108
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_109:
                            break
                        try:
                            try:
                                value_110 = local_t2p_l3545_d4b5320335_10.get()
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                value_112 = local_t2p_l3556_609aa072bd_100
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
                                local_t2p_l3557_9f20ba3c7f_115 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_117 = local_t2p_l3542_fcfa1af462_1.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l3557_9f20ba3c7f_115
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_118, value_120)
                                value_122 = not (value_121)
                                if value_122:
                                    _stmt_stack.append([])
                                    try:
                                        value_123 = local_t2p_l3542_fcfa1af462_1.get()
                                        _stmt_stack[-1].append(value_123)
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l3557_9f20ba3c7f_115
                                        value_126 = value_124.capacity
                                        try:
                                            value_124.cells.append(_Cell(value_125))
                                            value_127 = len(value_124.cells)
                                            value_124.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                                            if value_124.capacity != value_126:
                                                value_124.owner = object()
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
                                        value_128 = local_t2p_l3541_d0822df176_0.get()
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = local_t2p_l3557_9f20ba3c7f_115
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _Cell(True)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_130, value_132, value_133)
                                        if value_134:
                                            def value_135():
                                                nonlocal local_t2p_l3556_609aa072bd_100, local_t2p_l3557_9f20ba3c7f_115
                                                with _roots.heap.statement_context:
                                                    value_136 = local_t2p_l3543_ede67e72dd_2.get()
                                                    _stmt_stack[-1].append(value_136)
                                                    if value_136 is None:
                                                        raise PortableFault(1, None)
                                                    value_137 = value_136.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = local_t2p_l3557_9f20ba3c7f_115
                                                    value_139 = value_137.capacity
                                                    try:
                                                        value_137.cells.append(_Cell(value_138))
                                                        value_140 = len(value_137.cells)
                                                        value_137.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
                                                        if value_137.capacity != value_139:
                                                            value_137.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_135()
                                        else:
                                            pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_141 = local_t2p_l3556_609aa072bd_100
                                value_142 = value_141 + 1.0
                                local_t2p_l3556_609aa072bd_100 = value_142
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
                    local_t2p_l3558_f02ceb81fd_142 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_144 = local_t2p_l3558_f02ceb81fd_142
                            value_145 = local_t2p_l3549_ce3a1af4fc_20.get()
                            if value_145 is None:
                                raise PortableFault(1, None)
                            value_146 = value_145.get()
                            value_147 = len(value_146.cells)
                            value_148 = int(value_147) & ((1 << 64) - 1)
                            value_149 = float(value_148)
                            value_150 = value_144 < value_149
                            value_151 = value_150
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_151:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_152 = local_t2p_l3549_ce3a1af4fc_20.get()
                                    if value_152 is None:
                                        raise PortableFault(1, None)
                                    value_153 = value_152.get()
                                    value_154 = local_t2p_l3558_f02ceb81fd_142
                                    value_155 = value_154
                                    if math.isnan(value_155):
                                        value_155 = 0
                                    elif math.isinf(value_155):
                                        value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                    else:
                                        value_155 = int(value_155)
                                    value_156 = int(value_155) & ((1 << 64) - 1)
                                    if value_156 < 0 or value_156 >= len(value_153.cells):
                                        raise PortableFault(1, None)
                                    value_157 = value_153.cells[value_156].get()
                                    local_t2p_l3559_ac8d23812e_157 = _roots.bind(_Cell(value_157))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_159 = local_t2p_l3559_ac8d23812e_157.get()
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
                                    value_162 = _storage._copy_722c8d56560652(value_161, False)
                                    local_t2p_l3560_2dabadeb34_162 = _roots.bind(_Cell(value_162))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_164 = local_t2p_l3560_2dabadeb34_162.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _storage._read_tag_722c8d56560652(value_164, _roots.operands[-1])
                                    value_166 = value_165 == 4
                                    value_167 = value_166
                                    if value_166:
                                        value_168 = local_t2p_l3542_fcfa1af462_1.get()
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l3560_2dabadeb34_162.get()
                                        _stmt_stack[-1].append(value_170)
                                        if value_170.tag != 4:
                                            raise PortableFault(1, None)
                                        value_171 = value_170._read(0)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_169, value_172)
                                        value_174 = not (value_173)
                                        value_167 = value_174
                                    if value_167:
                                        def value_175():
                                            nonlocal local_t2p_l3558_f02ceb81fd_142
                                            with _roots.heap.statement_context:
                                                value_176 = local_t2p_l3542_fcfa1af462_1.get()
                                                _stmt_stack[-1].append(value_176)
                                                if value_176 is None:
                                                    raise PortableFault(1, None)
                                                value_177 = value_176.get()
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = local_t2p_l3560_2dabadeb34_162.get()
                                                _stmt_stack[-1].append(value_178)
                                                if value_178.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_179 = value_178._read(0)
                                                value_180 = value_177.capacity
                                                try:
                                                    value_177.cells.append(_Cell(value_179))
                                                    value_181 = len(value_177.cells)
                                                    value_177.capacity = value_180 if value_181 <= value_180 else max(value_181, max(1, value_180 * 2))
                                                    if value_177.capacity != value_180:
                                                        value_177.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_182 = local_t2p_l3559_ac8d23812e_157.get()
                                                _stmt_stack[-1].append(value_182)
                                                if value_182 is None:
                                                    raise PortableFault(1, None)
                                                value_183 = value_182.get()
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = (value_183._fields[5].get() if value_183._addressed & (1 << 5) else value_183._fields[5])
                                                if value_184:
                                                    with _roots.heap.statement_context:
                                                        value_185 = local_t2p_l3543_ede67e72dd_2.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        if value_185 is None:
                                                            raise PortableFault(1, None)
                                                        value_186 = value_185.get()
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = local_t2p_l3560_2dabadeb34_162.get()
                                                        _stmt_stack[-1].append(value_187)
                                                        if value_187.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_188 = value_187._read(0)
                                                        value_189 = value_186.capacity
                                                        try:
                                                            value_186.cells.append(_Cell(value_188))
                                                            value_190 = len(value_186.cells)
                                                            value_186.capacity = value_189 if value_190 <= value_189 else max(value_190, max(1, value_189 * 2))
                                                            if value_186.capacity != value_189:
                                                                value_186.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_175()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_191 = local_t2p_l3558_f02ceb81fd_142
                                value_192 = value_191 + 1.0
                                local_t2p_l3558_f02ceb81fd_142 = value_192
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00 = False
def fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00(state, local_t2p_l3788_5e914b8f23_0, local_t2p_l3789_f969c2b7ad_1):
    "Generated function: fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00"
    global _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00 = True
    with state._heap.frame(state, (local_t2p_l3788_5e914b8f23_0, local_t2p_l3789_f969c2b7ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3788_5e914b8f23_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l3788_5e914b8f23_0.get()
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
            with _roots.heap.statement_context:
                value_8 = local_t2p_l3788_5e914b8f23_0.get()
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
                value_13 = value_12 == 1
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3788_5e914b8f23_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, value_16)
                            value_18 = not (value_17)
                            if value_18:
                                _stmt_stack.append([])
                                try:
                                    value_19 = _Cell("'preventExtensions' on proxy: trap returned falsish")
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
                            value_21 = local_t2p_l3788_5e914b8f23_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l3790_1a03352664_24 = _roots.bind(_Cell(value_24))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3791_6fcf2a2e7b_25 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_27 = local_t2p_l3791_6fcf2a2e7b_25
                                        value_28 = local_t2p_l3790_1a03352664_24.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = len(value_29.cells)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        value_32 = float(value_31)
                                        value_33 = value_27 < value_32
                                        value_34 = value_33
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_34:
                                        break
                                    try:
                                        def value_35():
                                            nonlocal local_t2p_l3791_6fcf2a2e7b_25
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_36)
                                                    local_t2p_l3792_c3f9b5b158_36 = value_36
                                                    _roots.scopes[-1].append(local_t2p_l3792_c3f9b5b158_36)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_38 = local_t2p_l3792_c3f9b5b158_36
                                                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = _Cell("configurable")
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = False
                                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                                                    _stmt_stack[-1].append(value_43)
                                                    state._heap.poll()
                                                    value_44 = _Cell(value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, value_41, value_44)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_46 = local_t2p_l3789_f969c2b7ad_1.get()
                                                    if value_46:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_47 = local_t2p_l3788_5e914b8f23_0.get()
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = _Cell(value_48)
                                                                _stmt_stack[-1].append(value_49)
                                                                value_50 = local_t2p_l3790_1a03352664_24.get()
                                                                _stmt_stack[-1].append(value_50)
                                                                if value_50 is None:
                                                                    raise PortableFault(1, None)
                                                                value_51 = value_50.get()
                                                                _stmt_stack[-1].append(value_51)
                                                                value_52 = local_t2p_l3791_6fcf2a2e7b_25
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
                                                                value_56 = _storage._copy_722c8d56560652(value_55, False)
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_49, value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                local_t2p_l3793_cb784304fb_58 = value_58
                                                                _roots.scopes[-1].append(local_t2p_l3793_cb784304fb_58)
                                                            with _roots.heap.statement_context:
                                                                value_60 = local_t2p_l3793_cb784304fb_58
                                                                value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                                                                value_62 = value_61 == 0
                                                                if value_62:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_63 = local_t2p_l3793_cb784304fb_58
                                                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                                                _stmt_stack[-1].append(value_64)
                                                                value_65 = _Cell(value_64)
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell("writable")
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_65, value_66)
                                                                if value_67:
                                                                    with _roots.heap.statement_context:
                                                                        value_68 = local_t2p_l3792_c3f9b5b158_36
                                                                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                                                                        _stmt_stack[-1].append(value_69)
                                                                        value_70 = _Cell(value_69)
                                                                        _stmt_stack[-1].append(value_70)
                                                                        value_71 = _Cell("writable")
                                                                        _stmt_stack[-1].append(value_71)
                                                                        value_72 = False
                                                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                                                                        _stmt_stack[-1].append(value_73)
                                                                        state._heap.poll()
                                                                        value_74 = _Cell(value_73)
                                                                        _stmt_stack[-1].append(value_74)
                                                                        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, value_71, value_74)
                                                                else:
                                                                    pass
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_76 = local_t2p_l3788_5e914b8f23_0.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _storage._copy_722c8d56560652(value_76, False)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = local_t2p_l3790_1a03352664_24.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l3791_6fcf2a2e7b_25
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
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell(value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = local_t2p_l3792_c3f9b5b158_36
                                                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _Cell(True)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_78, value_86, value_89, value_90)
                                        value_35()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_92():
                                            nonlocal local_t2p_l3791_6fcf2a2e7b_25
                                            try:
                                                value_93 = local_t2p_l3791_6fcf2a2e7b_25
                                                value_94 = value_93 + 1.0
                                                local_t2p_l3791_6fcf2a2e7b_25 = value_94
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_92()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_95 = local_t2p_l3788_5e914b8f23_0.get()
                            value_96 = _storage._copy_722c8d56560652(value_95, False)
                            _roots.operands[0].append(value_96)
                            return value_96
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l3788_5e914b8f23_0.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_99)
                value_101 = not (value_100)
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l3789_f969c2b7ad_1.get()
                        if value_102:
                            value_103 = "Cannot freeze"
                        else:
                            value_103 = "Cannot seal"
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_106 = local_t2p_l3788_5e914b8f23_0.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _storage._copy_722c8d56560652(value_106, False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l3794_19e1c60935_109 = value_109
                _roots.scopes[-1].append(local_t2p_l3794_19e1c60935_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_111 = local_t2p_l3788_5e914b8f23_0.get()
                if value_111.tag != 7:
                    raise PortableFault(1, None)
                value_112 = value_111._read(0)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                value_114 = (value_113._fields[6].get() if value_113._addressed & (1 << 6) else value_113._fields[6])
                value_115 = _storage._copy_bd2038ed2e069f(value_114, False)
                local_t2p_l3795_7f03476849_115 = _roots.bind(_Cell(value_115))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_117 = local_t2p_l3795_7f03476849_115.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _storage._read_tag_bd2038ed2e069f(value_117, _roots.operands[-1])
                value_119 = value_118 == 3
                if value_119:
                    try:
                        value_120 = None
                        try:
                            value_122 = local_t2p_l3795_7f03476849_115.get()
                            if value_122.tag != 3:
                                raise PortableFault(1, None)
                            value_123 = value_122._read(2)
                            if value_123 is None:
                                raise PortableFault(1, None)
                            value_124 = value_123.get()
                            value_121 = value_124
                        except PortableFault as value_125:
                            value_120 = value_125
                            value_121 = None
                        if value_120 is not None:
                            raise value_120
                        value_121._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_126 = local_t2p_l3789_f969c2b7ad_1.get()
                        if value_126:
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l3788_5e914b8f23_0.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _storage._copy_722c8d56560652(value_127, False)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_129)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                    local_t2p_l3796_51a91ac0ee_130 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_132 = local_t2p_l3796_51a91ac0ee_130
                                            value_133 = local_t2p_l3788_5e914b8f23_0.get()
                                            if value_133.tag != 7:
                                                raise PortableFault(1, None)
                                            value_134 = value_133._read(0)
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            value_136 = (value_135._fields[3].get() if value_135._addressed & (1 << 3) else value_135._fields[3])
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_138 = len(value_137.cells)
                                            value_139 = int(value_138) & ((1 << 64) - 1)
                                            value_140 = float(value_139)
                                            value_141 = value_132 < value_140
                                            value_142 = value_141
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_142:
                                            break
                                        try:
                                            def value_143():
                                                nonlocal local_t2p_l3796_51a91ac0ee_130
                                                try:
                                                    value_144 = None
                                                    try:
                                                        value_146 = local_t2p_l3788_5e914b8f23_0.get()
                                                        if value_146.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_147 = value_146._read(0)
                                                        if value_147 is None:
                                                            raise PortableFault(1, None)
                                                        value_148 = value_147.get()
                                                        value_149 = (value_148._fields[3].get() if value_148._addressed & (1 << 3) else value_148._fields[3])
                                                        if value_149 is None:
                                                            raise PortableFault(1, None)
                                                        value_150 = value_149.get()
                                                        value_151 = local_t2p_l3796_51a91ac0ee_130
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
                                                        if value_154 is None:
                                                            raise PortableFault(1, None)
                                                        value_155 = value_154.get()
                                                        value_145 = value_155
                                                    except PortableFault as value_156:
                                                        value_144 = value_156
                                                        value_145 = None
                                                    if value_144 is not None:
                                                        raise value_144
                                                    value_145._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_143()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_157():
                                                nonlocal local_t2p_l3796_51a91ac0ee_130
                                                try:
                                                    value_158 = local_t2p_l3796_51a91ac0ee_130
                                                    value_159 = value_158 + 1.0
                                                    local_t2p_l3796_51a91ac0ee_130 = value_159
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_157()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    try:
                        value_160 = local_t2p_l3788_5e914b8f23_0.get()
                        value_161 = _storage._copy_722c8d56560652(value_160, False)
                        _roots.operands[0].append(value_161)
                        return value_161
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3797_23bbb3c59a_161 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_163 = local_t2p_l3797_23bbb3c59a_161
                            value_164 = local_t2p_l3794_19e1c60935_109
                            if value_164 is None:
                                raise PortableFault(1, None)
                            value_165 = value_164.get()
                            value_166 = len(value_165.cells)
                            value_167 = int(value_166) & ((1 << 64) - 1)
                            value_168 = float(value_167)
                            value_169 = value_163 < value_168
                            value_170 = value_169
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_170:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_171 = local_t2p_l3794_19e1c60935_109
                                    if value_171 is None:
                                        raise PortableFault(1, None)
                                    value_172 = value_171.get()
                                    value_173 = local_t2p_l3797_23bbb3c59a_161
                                    value_174 = value_173
                                    if math.isnan(value_174):
                                        value_174 = 0
                                    elif math.isinf(value_174):
                                        value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                    else:
                                        value_174 = int(value_174)
                                    value_175 = int(value_174) & ((1 << 64) - 1)
                                    if value_175 < 0 or value_175 >= len(value_172.cells):
                                        raise PortableFault(1, None)
                                    value_176 = value_172.cells[value_175].get()
                                    value_177 = _storage._copy_722c8d56560652(value_176, False)
                                    local_t2p_l3798_be457ca50d_177 = _roots.bind(_Cell(value_177))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_179 = local_t2p_l3795_7f03476849_115.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _storage._read_tag_bd2038ed2e069f(value_179, _roots.operands[-1])
                                    value_181 = value_180 == 30
                                    value_182 = value_181
                                    if value_181:
                                        value_183 = local_t2p_l3798_be457ca50d_177.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _storage._read_tag_722c8d56560652(value_183, _roots.operands[-1])
                                        value_185 = value_184 == 4
                                        value_182 = value_185
                                    if value_182:
                                        def value_186():
                                            nonlocal local_t2p_l3797_23bbb3c59a_161
                                            _stmt_stack.append([])
                                            try:
                                                value_187 = local_t2p_l3795_7f03476849_115.get()
                                                _stmt_stack[-1].append(value_187)
                                                if value_187.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_188 = value_187._read(1)
                                                _stmt_stack[-1].append(value_188)
                                                value_189 = _Cell(value_188)
                                                _stmt_stack[-1].append(value_189)
                                                value_190 = local_t2p_l3798_be457ca50d_177.get()
                                                _stmt_stack[-1].append(value_190)
                                                if value_190.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_191 = value_190._read(0)
                                                value_192 = _Cell(value_191)
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_189, value_192)
                                                local_t2p_l3799_11c504223d_193 = value_193
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_195 = local_t2p_l3799_11c504223d_193
                                                value_196 = value_195 >= 0.0
                                                if value_196:
                                                    with _roots.heap.statement_context:
                                                        value_197 = local_t2p_l3795_7f03476849_115.get()
                                                        _stmt_stack[-1].append(value_197)
                                                        if value_197.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_198 = value_197._read(0)
                                                        _stmt_stack[-1].append(value_198)
                                                        if value_198 is None:
                                                            raise PortableFault(1, None)
                                                        value_199 = value_198.get()
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = local_t2p_l3799_11c504223d_193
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
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(True)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_204, value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                    with _roots.heap.statement_context:
                                                        value_207 = local_t2p_l3789_f969c2b7ad_1.get()
                                                        if value_207:
                                                            with _roots.heap.statement_context:
                                                                value_208 = local_t2p_l3798_be457ca50d_177.get()
                                                                _stmt_stack[-1].append(value_208)
                                                                if value_208.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_209 = value_208._read(0)
                                                                value_210 = value_209 + ""
                                                                value_211 = "Cannot redefine property: " + value_210
                                                                value_212 = _Cell(value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                _roots.operands[0].append(value_213)
                                                                return (value_213,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        _forwarded = value_186()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_214 = local_t2p_l3788_5e914b8f23_0.get()
                                    _stmt_stack[-1].append(value_214)
                                    if value_214.tag != 7:
                                        raise PortableFault(1, None)
                                    value_215 = value_214._read(0)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = local_t2p_l3798_be457ca50d_177.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _storage._copy_722c8d56560652(value_217, False)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_216, value_219)
                                    local_t2p_l3800_3cfd08c112_220 = value_220
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_222 = local_t2p_l3800_3cfd08c112_220
                                    value_223 = value_222 >= 0.0
                                    if value_223:
                                        def value_224():
                                            nonlocal local_t2p_l3797_23bbb3c59a_161, local_t2p_l3800_3cfd08c112_220
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_225 = local_t2p_l3788_5e914b8f23_0.get()
                                                    if value_225.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_226 = value_225._read(0)
                                                    if value_226 is None:
                                                        raise PortableFault(1, None)
                                                    value_227 = value_226.get()
                                                    value_228 = (value_227._fields[3].get() if value_227._addressed & (1 << 3) else value_227._fields[3])
                                                    if value_228 is None:
                                                        raise PortableFault(1, None)
                                                    value_229 = value_228.get()
                                                    value_230 = local_t2p_l3800_3cfd08c112_220
                                                    value_231 = value_230
                                                    if math.isnan(value_231):
                                                        value_231 = 0
                                                    elif math.isinf(value_231):
                                                        value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                                                    else:
                                                        value_231 = int(value_231)
                                                    value_232 = int(value_231) & ((1 << 64) - 1)
                                                    if value_232 < 0 or value_232 >= len(value_229.cells):
                                                        raise PortableFault(1, None)
                                                    value_233 = value_229.cells[value_232].get()
                                                    local_t2p_l3801_67aa01617e_233 = value_233
                                                    _roots.scopes[-1].append(local_t2p_l3801_67aa01617e_233)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_235 = local_t2p_l3789_f969c2b7ad_1.get()
                                                    value_236 = value_235
                                                    if value_235:
                                                        value_237 = local_t2p_l3801_67aa01617e_233
                                                        if value_237 is None:
                                                            raise PortableFault(1, None)
                                                        value_238 = value_237.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = (value_238._fields[4].get() if value_238._addressed & (1 << 4) else value_238._fields[4])
                                                        value_240 = not (value_239)
                                                        value_236 = value_240
                                                    if value_236:
                                                        with _roots.heap.statement_context:
                                                            value_241 = local_t2p_l3801_67aa01617e_233
                                                            if value_241 is None:
                                                                raise PortableFault(1, None)
                                                            value_242 = value_241.get()
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = (value_242._fields[8].get() if value_242._addressed & (1 << 8) else value_242._fields[8])
                                                            value_244 = value_243 == ""
                                                            if value_244:
                                                                with _roots.heap.statement_context:
                                                                    value_245 = None
                                                                    try:
                                                                        value_247 = local_t2p_l3801_67aa01617e_233
                                                                        if value_247 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_248 = value_247.get()
                                                                        _stmt_stack[-1].append(value_248)
                                                                        value_246 = value_248
                                                                    except PortableFault as value_249:
                                                                        value_245 = value_249
                                                                        value_246 = None
                                                                    value_250 = local_t2p_l3788_5e914b8f23_0.get()
                                                                    _stmt_stack[-1].append(value_250)
                                                                    if value_250.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_251 = value_250._read(0)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = _Cell(value_251)
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = local_t2p_l3801_67aa01617e_233
                                                                    value_254 = _Cell(value_253)
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_252, value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    if value_245 is not None:
                                                                        raise value_245
                                                                    value_246._cell(1).value = _storage._store_722c8d56560652(value_246._cell(1).value, value_255)
                                                            else:
                                                                pass
                                                        try:
                                                            value_256 = None
                                                            try:
                                                                value_258 = local_t2p_l3801_67aa01617e_233
                                                                if value_258 is None:
                                                                    raise PortableFault(1, None)
                                                                value_259 = value_258.get()
                                                                value_257 = value_259
                                                            except PortableFault as value_260:
                                                                value_256 = value_260
                                                                value_257 = None
                                                            if value_256 is not None:
                                                                raise value_256
                                                            value_257._cell(6).value = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_261 = local_t2p_l3798_be457ca50d_177.get()
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = _storage._read_tag_722c8d56560652(value_261, _roots.operands[-1])
                                                            value_263 = value_262 == 4
                                                            if value_263:
                                                                with _roots.heap.statement_context:
                                                                    value_264 = local_t2p_l3788_5e914b8f23_0.get()
                                                                    _stmt_stack[-1].append(value_264)
                                                                    if value_264.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_265 = value_264._read(0)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = _Cell(value_265)
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = local_t2p_l3798_be457ca50d_177.get()
                                                                    _stmt_stack[-1].append(value_267)
                                                                    if value_267.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_268 = value_267._read(0)
                                                                    value_269 = _Cell(value_268)
                                                                    _stmt_stack[-1].append(value_269)
                                                                    value_270 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_266, value_269)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                                try:
                                                    value_271 = None
                                                    try:
                                                        value_273 = local_t2p_l3801_67aa01617e_233
                                                        if value_273 is None:
                                                            raise PortableFault(1, None)
                                                        value_274 = value_273.get()
                                                        value_272 = value_274
                                                    except PortableFault as value_275:
                                                        value_271 = value_275
                                                        value_272 = None
                                                    if value_271 is not None:
                                                        raise value_271
                                                    value_272._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_224()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_276 = local_t2p_l3797_23bbb3c59a_161
                                value_277 = value_276 + 1.0
                                local_t2p_l3797_23bbb3c59a_161 = value_277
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
                value_278 = local_t2p_l3788_5e914b8f23_0.get()
                value_279 = _storage._copy_722c8d56560652(value_278, False)
                _roots.operands[0].append(value_279)
                return value_279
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

_linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e = False
def fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e(state, local_t2p_l3973_1c11759685_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e"
    global _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e = True
    with state._heap.frame(state, (local_t2p_l3973_1c11759685_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l3973_1c11759685_0.get()
                    value_3 = _storage._read_tag_722c8d56560652(value_2, None)
                    local_t2p_l3974_feccb46f36_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l3974_feccb46f36_3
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
                            value_7 = local_t2p_l3974_feccb46f36_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "null"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l3974_feccb46f36_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l3974_feccb46f36_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l3973_1c11759685_0.get()
                                                _stmt_stack[-1].append(value_12)
                                                if value_12.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_13 = value_12._read(0)
                                                if value_13:
                                                    value_14 = "true"
                                                else:
                                                    value_14 = "false"
                                                raise _Return(value_14)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        def value_15():
                                            nonlocal local_t2p_l3974_feccb46f36_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l3974_feccb46f36_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        value_18 = local_t2p_l3973_1c11759685_0.get()
                                                        _stmt_stack[-1].append(value_18)
                                                        if value_18.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_19 = value_18._read(0)
                                                        value_20 = value_19 == 0.0
                                                        value_21 = value_20
                                                        if value_20:
                                                            value_22 = local_t2p_l3973_1c11759685_0.get()
                                                            _stmt_stack[-1].append(value_22)
                                                            if value_22.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_23 = value_22._read(0)
                                                            if value_23 == 0.0:
                                                                value_24 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_23))
                                                            else:
                                                                value_24 = 1.0 / value_23
                                                            value_25 = value_24 < 0.0
                                                            value_21 = value_25
                                                        if value_21:
                                                            with _roots.heap.statement_context:
                                                                raise _Return("-0")
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_26 = local_t2p_l3973_1c11759685_0.get()
                                                                if value_26.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_27 = value_26._read(0)
                                                                local_t2p_l3975_583f97c7e8_27 = value_27
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_29 = local_t2p_l3975_583f97c7e8_27
                                                            value_30 = value_29 == 0.0
                                                            if value_30:
                                                                value_31 = "0"
                                                            else:
                                                                value_32 = local_t2p_l3975_583f97c7e8_27
                                                                value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                                                value_31 = value_33
                                                            value_34 = _roots.keep(value_31)
                                                        value_35 = value_34 + ""
                                                        value_36 = "" + value_35
                                                        raise _Return(value_36)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_37 = local_t2p_l3974_feccb46f36_3
                                                        value_38 = value_37 == 5
                                                        if value_38:
                                                            with _roots.heap.statement_context:
                                                                value_39 = local_t2p_l3973_1c11759685_0.get()
                                                                _stmt_stack[-1].append(value_39)
                                                                if value_39.tag != 5:
                                                                    raise PortableFault(1, None)
                                                                value_40 = value_39._read(0)
                                                                value_41 = _Cell(value_40)
                                                                _stmt_stack[-1].append(value_41)
                                                                value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_41)
                                                                _stmt_stack[-1].append(value_42)
                                                                value_43 = _Cell(value_42)
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, value_43)
                                                                raise _Return(value_44)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_45 = local_t2p_l3974_feccb46f36_3
                                                                value_46 = value_45 == 4
                                                                if value_46:
                                                                    with _roots.heap.statement_context:
                                                                        value_47 = local_t2p_l3973_1c11759685_0.get()
                                                                        _stmt_stack[-1].append(value_47)
                                                                        if value_47.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_48 = value_47._read(0)
                                                                        raise _Return(value_48)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_49 = local_t2p_l3974_feccb46f36_3
                                                                        value_50 = value_49 == 6
                                                                        if value_50:
                                                                            with _roots.heap.statement_context:
                                                                                value_51 = local_t2p_l3973_1c11759685_0.get()
                                                                                _stmt_stack[-1].append(value_51)
                                                                                if value_51.tag != 6:
                                                                                    raise PortableFault(1, None)
                                                                                value_52 = value_51._read(0)
                                                                                _stmt_stack[-1].append(value_52)
                                                                                value_53 = _Cell(value_52)
                                                                                _stmt_stack[-1].append(value_53)
                                                                                value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_53)
                                                                                raise _Return(value_54)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_55 = local_t2p_l3974_feccb46f36_3
                                                                                value_56 = value_55 == 8
                                                                                if value_56:
                                                                                    def value_57():
                                                                                        nonlocal local_t2p_l3974_feccb46f36_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_58 = local_t2p_l3973_1c11759685_0.get()
                                                                                            _stmt_stack[-1].append(value_58)
                                                                                            if value_58.tag != 8:
                                                                                                raise PortableFault(1, None)
                                                                                            value_59 = value_58._read(0)
                                                                                            value_60 = value_59 + "n"
                                                                                            raise _Return(value_60)
                                                                                    value_57()
                                                                                else:
                                                                                    def value_61():
                                                                                        nonlocal local_t2p_l3974_feccb46f36_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_62 = local_t2p_l3974_feccb46f36_3
                                                                                            value_63 = value_62 == 7
                                                                                            if value_63:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_64 = _Cell("t2p: console.log of an object (util.inspect) is not translated yet")
                                                                                                    _stmt_stack[-1].append(value_64)
                                                                                                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_64)
                                                                                                    _stmt_stack[-1].append(value_65)
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return("")
                                                                                            else:
                                                                                                pass
                                                                                    value_61()
                                        value_15()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0 = False
def fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0(state, local_t2p_l4073_a82ea8eb1b_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0"
    global _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0 = True
    with state._heap.frame(state, (local_t2p_l4073_a82ea8eb1b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4073_a82ea8eb1b_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_3)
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

_linked_fn_t2p_rt_core_ts_power_385957____87d4206a12 = False
def fn_t2p_rt_core_ts_power_385957____87d4206a12(state, local_t2p_l4176_2c010a75e2_0, local_t2p_l4177_5b6026507c_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_power_385957____87d4206a12"
    global _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12 = True
    with state._heap.frame(state, (local_t2p_l4176_2c010a75e2_0, local_t2p_l4177_5b6026507c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4177_5b6026507c_1.get()
                value_4 = local_t2p_l4177_5b6026507c_1.get()
                value_5 = value_3 != value_4
                if value_5:
                    try:
                        value_6 = local_t2p_l4177_5b6026507c_1.get()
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
                value_7 = local_t2p_l4177_5b6026507c_1.get()
                value_8 = value_7 == 0.0
                if value_8:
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
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4176_2c010a75e2_0.get()
                value_10 = local_t2p_l4176_2c010a75e2_0.get()
                value_11 = value_9 != value_10
                if value_11:
                    try:
                        value_12 = local_t2p_l4176_2c010a75e2_0.get()
                        return value_12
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
                value_13 = local_t2p_l4176_2c010a75e2_0.get()
                value_14 = value_13 < 0.0
                if value_14:
                    value_16 = local_t2p_l4176_2c010a75e2_0.get()
                    value_17 = -(value_16)
                    value_15 = value_17
                else:
                    value_18 = local_t2p_l4176_2c010a75e2_0.get()
                    value_15 = value_18
                local_t2p_l4178_84265dcc3b_18 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_20 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_20 = 1.0 / 0.0
                local_t2p_l4179_ded4bc8d5d_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4177_5b6026507c_1.get()
                value_23 = local_t2p_l4179_ded4bc8d5d_20
                value_24 = value_22 == value_23
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l4177_5b6026507c_1.get()
                    value_27 = local_t2p_l4179_ded4bc8d5d_20
                    value_28 = -(value_27)
                    value_29 = value_26 == value_28
                    value_25 = value_29
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l4178_84265dcc3b_18
                        value_31 = value_30 == 1.0
                        if value_31:
                            if 0.0 == 0.0:
                                value_33 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                            else:
                                value_33 = 0.0 / 0.0
                            value_32 = value_33
                        else:
                            value_34 = local_t2p_l4178_84265dcc3b_18
                            value_35 = value_34 > 1.0
                            value_36 = local_t2p_l4177_5b6026507c_1.get()
                            value_37 = value_36 > 0.0
                            value_38 = value_35 == value_37
                            if value_38:
                                value_40 = local_t2p_l4179_ded4bc8d5d_20
                                value_39 = value_40
                            else:
                                value_39 = 0.0
                            value_32 = value_39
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
            try:
                value_41 = local_t2p_l4177_5b6026507c_1.get()
                if 1.0 == 0.0:
                    value_42 = float('nan')
                else:
                    try:
                        value_42 = math.fmod(value_41, 1.0)
                    except ValueError:
                        value_42 = float('nan')
                value_43 = value_42 == 0.0
                local_t2p_l4180_df8b8fd982_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = local_t2p_l4176_2c010a75e2_0.get()
                value_46 = value_45 < 0.0
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l4176_2c010a75e2_0.get()
                    value_49 = value_48 == 0.0
                    value_50 = value_49
                    if value_49:
                        value_51 = local_t2p_l4176_2c010a75e2_0.get()
                        if value_51 == 0.0:
                            value_52 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_51))
                        else:
                            value_52 = 1.0 / value_51
                        value_53 = value_52 < 0.0
                        value_50 = value_53
                    value_47 = value_50
                local_t2p_l4181_a0673abf6f_53 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_55 = local_t2p_l4181_a0673abf6f_53
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l4180_df8b8fd982_43
                    value_56 = value_57
                value_58 = value_56
                if value_56:
                    value_59 = local_t2p_l4177_5b6026507c_1.get()
                    if 2.0 == 0.0:
                        value_60 = float('nan')
                    else:
                        try:
                            value_60 = math.fmod(value_59, 2.0)
                        except ValueError:
                            value_60 = float('nan')
                    value_61 = value_60 != 0.0
                    value_58 = value_61
                local_t2p_l4182_87862a8851_61 = value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4183_916ea17806_62 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l4178_84265dcc3b_18
                value_65 = value_64 == 0.0
                value_66 = value_65
                if not value_65:
                    value_67 = local_t2p_l4178_84265dcc3b_18
                    value_68 = local_t2p_l4179_ded4bc8d5d_20
                    value_69 = value_67 == value_68
                    value_66 = value_69
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l4178_84265dcc3b_18
                        value_71 = local_t2p_l4179_ded4bc8d5d_20
                        value_72 = value_70 == value_71
                        value_73 = local_t2p_l4177_5b6026507c_1.get()
                        value_74 = value_73 > 0.0
                        value_75 = value_72 == value_74
                        if value_75:
                            value_77 = local_t2p_l4179_ded4bc8d5d_20
                            value_76 = value_77
                        else:
                            value_76 = 0.0
                        local_t2p_l4183_916ea17806_62 = value_76
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_78 = local_t2p_l4181_a0673abf6f_53
                        value_79 = value_78
                        if value_78:
                            value_80 = local_t2p_l4180_df8b8fd982_43
                            value_81 = not (value_80)
                            value_79 = value_81
                        if value_79:
                            try:
                                if 0.0 == 0.0:
                                    value_82 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_82 = 0.0 / 0.0
                                return value_82
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l4178_84265dcc3b_18
                                value_84 = value_83 != 1.0
                                if value_84:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l4178_84265dcc3b_18
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l4177_5b6026507c_1.get()
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_positivePower_384355____58cd984312(state, value_86, value_88)
                                        local_t2p_l4183_916ea17806_62 = value_89
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l4182_87862a8851_61
                if value_90:
                    value_92 = local_t2p_l4183_916ea17806_62
                    value_93 = -(value_92)
                    value_91 = value_93
                else:
                    value_94 = local_t2p_l4183_916ea17806_62
                    value_91 = value_94
                return value_91
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba = False
def fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba"
    global _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706 = False
def fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706(state):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706"
    global _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a = False
def fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a(state):
    "Generated function: fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a"
    global _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l71353_7a4e7c5957_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l71353_7a4e7c5957_2)
                            value_5 = value_4
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_8)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l71354_714d8f62c9_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l71354_714d8f62c9_9)
                            value_12 = value_11
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l71355_031ff693c1_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l71355_031ff693c1_13)
                            value_16 = value_15
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_1, "", "", value_5, value_6, 0.0, value_7, value_8, "", True, False, "", value_12, value_16))
                        local_t2p_l71356_21482e4777_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l71356_21482e4777_17)
                    value_20 = value_19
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsTypedArrayNames_53184___f58906d9a9(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypedArrayNames_53184___f58906d9a9"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("Uint8Array", "Int32Array", "Uint32Array", "Float64Array",)]
                        value_2 = _Vector(value_1, 4)
                        local_t2p_l71357_bff7fb380e_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71357_bff7fb380e_2)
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

def fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1073741824.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49(state):
    "Generated function: fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = "\t\n\u000b\f\r _-,;:!?.'\"()[]{}@*/\\&#%`^+<=>|~$0123456789".encode('utf-16-le')
                        def value_2(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_3 = value_2(value_1)
                        local_t2p_l71370_b5763e4bdf_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l71370_b5763e4bdf_3)
                    value_6 = value_5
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba = False
def fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba(state):
    "Generated function: fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba"
    global _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b = False
def fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244 = False
def fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e = False
def fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720 = False
def fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274128____f462977071(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a = False
def fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c = False
def fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2(state)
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

def fn_t2p_rt_core_ts_t2p_top_276076_done___ini_0d01b84d79(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276076_done___ini_0d01b84d79"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6(state)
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

_linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7 = False
def fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7(state):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7"
    global _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.get()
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

_linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77 = False
def fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77(state):
    "Generated function: fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77"
    global _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73(state):
    "Generated function: fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71378_edac00d3e8_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71378_edac00d3e8_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a = False
def fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7 = False
def fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9bfaa268e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0f7ce2fb51 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_45b27f57fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ae09be1a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b234ebadc2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorPrototype_66970___2b0e132aff(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d116105db = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68ebf99b17 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c037b38206 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272653_done___ini_51e5660c3b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_abc6a50f86 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_35f36158b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3fd65c3fd5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e09590b42e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_realmJobsRunning_404619___3d6f8de2d3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_46fb09e8b4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af123d9107 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4(state)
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
