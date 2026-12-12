# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be = False
def fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be"
    global _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_aa270f37c9f7, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be = True
    with state._heap.frame(state, (local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l639_d53044111a_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_aa270f37c9f7.fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l640_85f8367caa_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l640_85f8367caa_5.get()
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
                value_15 = local_t2p_l638_6444e06f1d_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                local_t2p_l641_85da2fe7a1_17 = _roots.bind(_Cell(value_17))
                _native_keys = None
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
                        local_t2p_l642_998f1173c8_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l642_998f1173c8_19)
                    value_22 = value_21
                local_t2p_l643_9b82357b6d_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l644_1fb6468999_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l644_1fb6468999_23
                            value_26 = local_t2p_l640_85f8367caa_5.get()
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
                                    value_33 = local_t2p_l640_85f8367caa_5.get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = local_t2p_l644_1fb6468999_23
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
                                    local_t2p_l645_e74e9d1d11_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l645_e74e9d1d11_38.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                    if value_42:
                                        value_44 = local_t2p_l645_e74e9d1d11_38.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_43 = value_48
                                    else:
                                        value_49 = local_t2p_l645_e74e9d1d11_38.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_43 = value_53
                                    local_t2p_l646_9f9576e58c_53 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                    local_t2p_l647_f7fab69391_55 = value_55
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l648_ad779565a6_56 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            if local_t2p_l644_1fb6468999_23 == 0 and not _stmt_heap.force_collection:
                                                _native_keys = _descriptor_index.NativeKeys.from_properties(value_17)
                                            if _native_keys is not None:
                                                local_t2p_l647_f7fab69391_55 = _native_keys.match(value_43)
                                                break
                                            try:
                                                value_58 = local_t2p_l648_ad779565a6_56
                                                value_59 = local_t2p_l641_85da2fe7a1_17.get()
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
                                                    nonlocal local_t2p_l644_1fb6468999_23, local_t2p_l647_f7fab69391_55, local_t2p_l648_ad779565a6_56
                                                    with _roots.heap.statement_context:
                                                        value_67 = local_t2p_l641_85da2fe7a1_17.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l648_ad779565a6_56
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
                                                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l646_9f9576e58c_53.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_76, value_79)
                                                        if value_80:
                                                            try:
                                                                value_81 = local_t2p_l648_ad779565a6_56
                                                                local_t2p_l647_f7fab69391_55 = value_81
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
                                                    nonlocal local_t2p_l644_1fb6468999_23, local_t2p_l647_f7fab69391_55, local_t2p_l648_ad779565a6_56
                                                    try:
                                                        value_83 = local_t2p_l648_ad779565a6_56
                                                        value_84 = value_83 + 1.0
                                                        local_t2p_l648_ad779565a6_56 = value_84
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
                                    value_85 = local_t2p_l647_f7fab69391_55
                                    value_86 = value_85 >= 0.0
                                    if value_86:
                                        def value_87():
                                            nonlocal local_t2p_l644_1fb6468999_23, local_t2p_l647_f7fab69391_55
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_88 = local_t2p_l641_85da2fe7a1_17.get()
                                                    if value_88 is None:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88.get()
                                                    value_90 = local_t2p_l647_f7fab69391_55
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
                                                    local_t2p_l649_05842a0753_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l649_05842a0753_93)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_95 = local_t2p_l649_05842a0753_93
                                                    if value_95 is None:
                                                        raise PortableFault(1, None)
                                                    value_96 = value_95.get()
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = (value_96._fields[4].get() if value_96._addressed & (1 << 4) else value_96._fields[4])
                                                    value_98 = local_t2p_l645_e74e9d1d11_38.get()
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
                                                            value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_104 = local_t2p_l649_05842a0753_93
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = local_t2p_l645_e74e9d1d11_38.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    if value_109 is None:
                                                        raise PortableFault(1, None)
                                                    value_110 = value_109.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = local_t2p_l645_e74e9d1d11_38.get()
                                                    _stmt_stack[-1].append(value_113)
                                                    if value_113 is None:
                                                        raise PortableFault(1, None)
                                                    value_114 = value_113.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = (value_114._fields[9].get() if value_114._addressed & (1 << 9) else value_114._fields[9])
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2(state, value_108, value_112, value_116)
                                                with _roots.heap.statement_context:
                                                    value_118 = local_t2p_l643_9b82357b6d_22.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    if value_118 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_118.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_120 = local_t2p_l646_9f9576e58c_53.get()
                                                            value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                                            value_122 = local_t2p_l649_05842a0753_93
                                                            if value_122 is None:
                                                                raise PortableFault(1, None)
                                                            value_123 = value_122.get()
                                                            value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                                                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                            value_126 = local_t2p_l649_05842a0753_93
                                                            if value_126 is None:
                                                                raise PortableFault(1, None)
                                                            value_127 = value_126.get()
                                                            value_128 = (value_127._fields[2].get() if value_127._addressed & (1 << 2) else value_127._fields[2])
                                                            value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                                            value_130 = local_t2p_l649_05842a0753_93
                                                            if value_130 is None:
                                                                raise PortableFault(1, None)
                                                            value_131 = value_130.get()
                                                            value_132 = (value_131._fields[3].get() if value_131._addressed & (1 << 3) else value_131._fields[3])
                                                            value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                            value_134 = local_t2p_l649_05842a0753_93
                                                            if value_134 is None:
                                                                raise PortableFault(1, None)
                                                            value_135 = value_134.get()
                                                            value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
                                                            value_137 = local_t2p_l645_e74e9d1d11_38.get()
                                                            if value_137 is None:
                                                                raise PortableFault(1, None)
                                                            value_138 = value_137.get()
                                                            value_139 = (value_138._fields[2].get() if value_138._addressed & (1 << 2) else value_138._fields[2])
                                                            value_140 = local_t2p_l645_e74e9d1d11_38.get()
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            value_142 = (value_141._fields[4].get() if value_141._addressed & (1 << 4) else value_141._fields[4])
                                                            value_143 = local_t2p_l645_e74e9d1d11_38.get()
                                                            if value_143 is None:
                                                                raise PortableFault(1, None)
                                                            value_144 = value_143.get()
                                                            value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                                                            value_146 = local_t2p_l649_05842a0753_93
                                                            if value_146 is None:
                                                                raise PortableFault(1, None)
                                                            value_147 = value_146.get()
                                                            value_148 = (value_147._fields[8].get() if value_147._addressed & (1 << 8) else value_147._fields[8])
                                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_121, value_125, value_129, value_133, value_136, value_139, value_142, value_145, value_148)
                                                            local_t2p_l650_18d74559bc_149 = _roots.bind(_Cell(value_149))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_151 = _roots.keep(local_t2p_l650_18d74559bc_149)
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
                                            nonlocal local_t2p_l644_1fb6468999_23, local_t2p_l647_f7fab69391_55
                                            with _roots.heap.statement_context:
                                                value_156 = local_t2p_l643_9b82357b6d_22.get()
                                                _stmt_stack[-1].append(value_156)
                                                if value_156 is None:
                                                    raise PortableFault(1, None)
                                                value_157 = value_156.get()
                                                _stmt_stack[-1].append(value_157)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_158 = local_t2p_l646_9f9576e58c_53.get()
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        if value_160 is None:
                                                            raise PortableFault(1, None)
                                                        value_161 = value_160.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = (value_161._fields[7].get() if value_161._addressed & (1 << 7) else value_161._fields[7])
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_166)
                                                        if value_166 is None:
                                                            raise PortableFault(1, None)
                                                        value_167 = value_166.get()
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = (value_167._fields[5].get() if value_167._addressed & (1 << 5) else value_167._fields[5])
                                                        value_169 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        if value_169 is None:
                                                            raise PortableFault(1, None)
                                                        value_170 = value_169.get()
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = (value_170._fields[2].get() if value_170._addressed & (1 << 2) else value_170._fields[2])
                                                        value_172 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_172)
                                                        if value_172 is None:
                                                            raise PortableFault(1, None)
                                                        value_173 = value_172.get()
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = (value_173._fields[4].get() if value_173._addressed & (1 << 4) else value_173._fields[4])
                                                        value_175 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_175)
                                                        if value_175 is None:
                                                            raise PortableFault(1, None)
                                                        value_176 = value_175.get()
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = (value_176._fields[3].get() if value_176._addressed & (1 << 3) else value_176._fields[3])
                                                        value_178 = local_t2p_l645_e74e9d1d11_38.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        if value_178 is None:
                                                            raise PortableFault(1, None)
                                                        value_179 = value_178.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = (value_179._fields[6].get() if value_179._addressed & (1 << 6) else value_179._fields[6])
                                                        if value_180:
                                                            value_181 = ""
                                                        else:
                                                            value_182 = local_t2p_l639_d53044111a_1.get()
                                                            value_183 = value_182 + "."
                                                            value_184 = local_t2p_l645_e74e9d1d11_38.get()
                                                            _stmt_stack[-1].append(value_184)
                                                            if value_184 is None:
                                                                raise PortableFault(1, None)
                                                            value_185 = value_184.get()
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                                                            value_187 = value_183 + value_186
                                                            value_181 = value_187
                                                        value_188 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_159, value_163, value_164, value_165, value_168, value_171, value_174, value_177, value_181))
                                                        local_t2p_l651_34cfb1359f_188 = _roots.bind(_Cell(value_188))
                                                    value_190 = _roots.keep(local_t2p_l651_34cfb1359f_188)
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
                                value_194 = local_t2p_l644_1fb6468999_23
                                value_195 = value_194 + 1.0
                                local_t2p_l644_1fb6468999_23 = value_195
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
                    local_t2p_l652_5894f26a25_195 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_197 = local_t2p_l652_5894f26a25_195
                            value_198 = local_t2p_l641_85da2fe7a1_17.get()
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
                                local_t2p_l653_07b27e793e_204 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l654_678a640f03_205 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        if _native_keys is not None:
                                            local_t2p_l653_07b27e793e_204 = _native_keys.known(local_t2p_l652_5894f26a25_195)
                                            break
                                        try:
                                            value_207 = local_t2p_l654_678a640f03_205
                                            value_208 = local_t2p_l640_85f8367caa_5.get()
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
                                                nonlocal local_t2p_l652_5894f26a25_195, local_t2p_l653_07b27e793e_204, local_t2p_l654_678a640f03_205
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_216 = local_t2p_l640_85f8367caa_5.get()
                                                        if value_216 is None:
                                                            raise PortableFault(1, None)
                                                        value_217 = value_216.get()
                                                        value_218 = local_t2p_l654_678a640f03_205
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
                                                        local_t2p_l655_353af15445_221 = value_221
                                                        _roots.scopes[-1].append(local_t2p_l655_353af15445_221)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_223 = local_t2p_l655_353af15445_221
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                                        if value_225:
                                                            value_227 = local_t2p_l655_353af15445_221
                                                            if value_227 is None:
                                                                raise PortableFault(1, None)
                                                            value_228 = value_227.get()
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = (value_228._fields[0].get() if value_228._addressed & (1 << 0) else value_228._fields[0])
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_226 = value_231
                                                        else:
                                                            value_232 = local_t2p_l655_353af15445_221
                                                            if value_232 is None:
                                                                raise PortableFault(1, None)
                                                            value_233 = value_232.get()
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_235)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_226 = value_236
                                                        local_t2p_l656_cd98ff9fb5_236 = value_226
                                                        _roots.scopes[-1].append(local_t2p_l656_cd98ff9fb5_236)
                                                    with _roots.heap.statement_context:
                                                        value_238 = local_t2p_l641_85da2fe7a1_17.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        if value_238 is None:
                                                            raise PortableFault(1, None)
                                                        value_239 = value_238.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = local_t2p_l652_5894f26a25_195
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
                                                        value_246 = _storage._copy_37f69ecb266d05(value_245, False)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = local_t2p_l656_cd98ff9fb5_236
                                                        value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_247, value_250)
                                                        if value_251:
                                                            try:
                                                                local_t2p_l653_07b27e793e_204 = True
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
                                                nonlocal local_t2p_l652_5894f26a25_195, local_t2p_l653_07b27e793e_204, local_t2p_l654_678a640f03_205
                                                try:
                                                    value_253 = local_t2p_l654_678a640f03_205
                                                    value_254 = value_253 + 1.0
                                                    local_t2p_l654_678a640f03_205 = value_254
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
                                value_255 = local_t2p_l653_07b27e793e_204
                                value_256 = not (value_255)
                                if value_256:
                                    _stmt_stack.append([])
                                    try:
                                        value_257 = local_t2p_l643_9b82357b6d_22.get()
                                        _stmt_stack[-1].append(value_257)
                                        if value_257 is None:
                                            raise PortableFault(1, None)
                                        value_258 = value_257.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = local_t2p_l641_85da2fe7a1_17.get()
                                        _stmt_stack[-1].append(value_259)
                                        if value_259 is None:
                                            raise PortableFault(1, None)
                                        value_260 = value_259.get()
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = local_t2p_l652_5894f26a25_195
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
                                value_267 = local_t2p_l652_5894f26a25_195
                                value_268 = value_267 + 1.0
                                local_t2p_l652_5894f26a25_195 = value_268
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
                value_269 = local_t2p_l638_6444e06f1d_0.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l643_9b82357b6d_22.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_270, value_272)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f = False
def fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, local_t2p_l864_9b48ecaf9c_0, local_t2p_l865_9958778c42_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f"
    global _linked_fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f, unit_232313f05355, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.own_data(local_t2p_l864_9b48ecaf9c_0.get(), local_t2p_l865_9958778c42_1)
            if _value is not None:
                _result = _storage._copy_37f69ecb266d05(_value, False)
                state._heap.poll((state, local_t2p_l864_9b48ecaf9c_0, local_t2p_l865_9958778c42_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l864_9b48ecaf9c_0, local_t2p_l865_9958778c42_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                        value_8 = value_7 == 4
                        if value_8:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l864_9b48ecaf9c_0.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9.tag != 4:
                                    raise PortableFault(1, None)
                                value_10 = value_9._read(0)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = local_t2p_l865_9958778c42_1.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12.tag != 4:
                                    raise PortableFault(1, None)
                                value_13 = value_12._read(0)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a(state, value_11, value_14)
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
                        value_16 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l864_9b48ecaf9c_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_19, value_22, value_25)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 5
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l864_9b48ecaf9c_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_33, value_36, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_41 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 3
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l864_9b48ecaf9c_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_47, value_50, value_53)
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
                value_55 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 2
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l864_9b48ecaf9c_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_61, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_69 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._read_tag_37f69ecb266d05(value_69, _roots.operands[-1])
                value_71 = value_70 == 0
                value_72 = value_71
                if not value_71:
                    value_73 = local_t2p_l864_9b48ecaf9c_0.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = _storage._read_tag_37f69ecb266d05(value_73, _roots.operands[-1])
                    value_75 = value_74 == 1
                    value_72 = value_75
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l864_9b48ecaf9c_0.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_78)
                        value_80 = "Cannot read properties of " + value_79
                        value_81 = value_80 + " (reading '"
                        value_82 = local_t2p_l865_9958778c42_1.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_84)
                        value_86 = value_81 + value_85
                        value_87 = value_86 + "')"
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_88)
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
                value_90 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l865_9958778c42_1.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l864_9b48ecaf9c_0.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_92, value_95, value_98)
                _stmt_stack[-1].append(value_99)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0 = False
def fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0"
    global _linked_fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0, unit_73e301235121, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0 = True
    with state._heap.frame(state, (local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l879_00509f165a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_5)
                if value_6:
                    value_7 = "function"
                else:
                    value_7 = "object"
                local_t2p_l881_b4a7eb71be_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l880_52670afae0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_11)
                value_13 = "Cannot assign to read only property '" + value_12
                value_14 = value_13 + "' of "
                value_15 = local_t2p_l881_b4a7eb71be_7
                value_16 = value_14 + value_15
                value_17 = value_16 + " '"
                value_18 = local_t2p_l879_00509f165a_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, value_20)
                value_22 = value_17 + value_21
                value_23 = value_22 + "'"
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2 = False
def fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2(state, local_t2p_l1072_381d99d455_0, local_t2p_l1073_d3f4cd62d8_1, local_t2p_l1074_a84142884e_2, local_t2p_l1075_ffeb29e619_3):
    "Generated function: fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2"
    global _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2 = True
    with state._heap.frame(state, (local_t2p_l1072_381d99d455_0, local_t2p_l1073_d3f4cd62d8_1, local_t2p_l1074_a84142884e_2, local_t2p_l1075_ffeb29e619_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: source generator iterator execution is not translated yet")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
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

_linked_fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f = False
def fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f"
    global _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f = True
    with state._heap.frame(state, (local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1108_afe448de57_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1110_fb1984120f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1111_d7942d751b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1111_d7942d751b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1111_d7942d751b_8
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 6
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l1111_d7942d751b_8
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_14 = value_17
                        except PortableFault as value_18:
                            value_13 = value_18
                            value_14 = None
                        value_19 = local_t2p_l1108_afe448de57_0.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l1110_fb1984120f_2.get()
                        value_22 = _Cell(value_21)
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [value_20, value_22])
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(5).value = _storage._store_798546d244897c(value_14._cell(5).value, value_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1111_d7942d751b_8
                        if value_24.tag != 6:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("length")
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l1109_d7d3661532_1.get()
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_26, value_27, value_31, value_32, value_33, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_36 = local_t2p_l1111_d7942d751b_8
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

_linked_fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2 = False
def fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1148_47a2de92d5_3):
    "Generated function: fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2"
    global _linked_fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2 = True
    with state._heap.frame(state, (local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1148_47a2de92d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1145_410750a4d8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1147_0f0441cc3f_2.get()
                        value_11 = "" + value_10
                        value_12 = value_11 + " is not a function"
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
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
                value_15 = local_t2p_l1145_410750a4d8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1148_47a2de92d5_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_17, value_20, value_22)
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

_linked_fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc = False
def fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc(state, local_t2p_l1275_9115866005_0, local_t2p_l1276_43936b19d9_1):
    "Generated function: fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc"
    global _linked_fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolToPrimitive_93721___25edff31bc = True
    with state._heap.frame(state, (local_t2p_l1275_9115866005_0, local_t2p_l1276_43936b19d9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1275_9115866005_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.toPrimitive]")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_symbolValue_93133____e69a985e86(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a = False
def fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a(state, local_t2p_l1364_02d590daf2_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a"
    global _linked_fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsToNumberChecked_103849__213cef467a = True
    with state._heap.frame(state, (local_t2p_l1364_02d590daf2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1364_02d590daf2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l1364_02d590daf2_0.get()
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

_linked_fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f = False
def fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f(state, local_t2p_l1517_e1e7112b94_0, local_t2p_l1518_a18278d261_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f"
    global _linked_fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f = True
    with state._heap.frame(state, (local_t2p_l1517_e1e7112b94_0, local_t2p_l1518_a18278d261_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1517_e1e7112b94_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trimEnd")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4(state, value_5, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7 = False
def fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7(state):
    "Generated function: fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7"
    global _linked_fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsStringGlobal_136703____75d2f86fd7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("String")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_135785____7e523cb38e), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_4, value_7)
                            _stmt_stack[-1].append(value_8)
                            local_t2p_l1728_bc9a76fea5_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l1728_bc9a76fea5_8)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1728_bc9a76fea5_8
                            value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                            value_12 = value_11 == 6
                            if value_12:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l1728_bc9a76fea5_8
                                    if value_13.tag != 6:
                                        raise PortableFault(1, None)
                                    value_14 = value_13._read(0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = value_17
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_18,))
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(False)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(False)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_15, value_16, value_20, value_21, value_22, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l1728_bc9a76fea5_8
                                    if value_25.tag != 6:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("fromCharCode")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7), (state, ))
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
                                    value_33 = local_t2p_l1728_bc9a76fea5_8
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("fromCodePoint")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92), (state, ))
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
                                    value_41 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l1728_bc9a76fea5_8
                                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(True)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_42, value_43, value_46, value_47, value_48, value_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_51 = local_t2p_l1728_bc9a76fea5_8
                            value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                            value_53 = value_52 == 6
                            if value_53:
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l1728_bc9a76fea5_8
                                    if value_54.tag != 6:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._read(0)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("String")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_56, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_59 = local_t2p_l1728_bc9a76fea5_8
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.value, value_60)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_61 = state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.get()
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

_linked_fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a = False
def fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a(state, local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1):
    "Generated function: fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a"
    global _linked_fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_arrayMap_142534____c7cf36071a = True
    with state._heap.frame(state, (local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1784_efa9f9f464_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1786_18075c2c29_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1785_f7aec42a27_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1787_4c4167fdca_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1787_4c4167fdca_11.get()
                _stmt_stack[-1].append(value_13)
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
                value_17 = local_t2p_l1785_f7aec42a27_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1788_4e6c2848ab_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1784_efa9f9f464_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1786_18075c2c29_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1789_cf36b144ac_27 = _roots.bind(_Cell(value_27))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1790_450274f35e_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l1790_450274f35e_28
                            value_31 = local_t2p_l1786_18075c2c29_6
                            value_32 = value_30 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l1790_450274f35e_28
                                            local_t2p_l1791_50f7ecbecc_34 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = local_t2p_l1791_50f7ecbecc_34
                                        value_37 = value_36 == 0.0
                                        if value_37:
                                            value_38 = "0"
                                        else:
                                            value_39 = local_t2p_l1791_50f7ecbecc_34
                                            value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                            value_38 = value_40
                                        value_41 = _roots.keep(value_38)
                                    value_42 = "" + value_41
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l1792_aca0c38372_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l1784_efa9f9f464_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1792_aca0c38372_44.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_48, value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l1786_18075c2c29_6, local_t2p_l1790_450274f35e_28
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l1789_cf36b144ac_27.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = local_t2p_l1792_aca0c38372_44.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = local_t2p_l1787_4c4167fdca_11.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = local_t2p_l1788_4e6c2848ab_20.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l1784_efa9f9f464_0.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l1792_aca0c38372_44.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_68, value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = local_t2p_l1790_450274f35e_28
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l1784_efa9f9f464_0.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _roots.keep(_Vector([value_73, value_77, value_80], 3))
                                                        local_t2p_l1793_b2f3ee854f_81 = _roots.bind(_Cell(value_81))
                                                    value_83 = _roots.keep(local_t2p_l1793_b2f3ee854f_81)
                                                    value_84 = value_83
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_62, value_65, value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_56, value_59, value_87)
                                        value_53()
                                    else:
                                        def value_89():
                                            nonlocal local_t2p_l1786_18075c2c29_6, local_t2p_l1790_450274f35e_28
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = local_t2p_l1789_cf36b144ac_27.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1(state, value_92)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_94 = local_t2p_l1790_450274f35e_28
                                value_95 = value_94 + 1.0
                                local_t2p_l1790_450274f35e_28 = value_95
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
                value_96 = local_t2p_l1789_cf36b144ac_27.get()
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[0].append(value_97)
                return value_97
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

_linked_fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e = False
def fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e(state, local_t2p_l1869_cfd063d77a_0, local_t2p_l1870_dd6130e573_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e"
    global _linked_fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIncludes_147071____74a075809e = True
    with state._heap.frame(state, (local_t2p_l1869_cfd063d77a_0, local_t2p_l1870_dd6130e573_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1869_cfd063d77a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1871_31683406bd_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1871_31683406bd_6
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell(False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_10)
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
                value_12 = local_t2p_l1870_dd6130e573_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1872_ea13bd2ce0_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1872_ea13bd2ce0_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1870_dd6130e573_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1871_31683406bd_6
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_21, value_23, value_24)
                local_t2p_l1873_5d89422a0c_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_27 = local_t2p_l1873_5d89422a0c_25
                    local_t2p_l1874_3c5f62cc84_27 = value_27
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l1874_3c5f62cc84_27
                            value_30 = local_t2p_l1871_31683406bd_6
                            value_31 = value_29 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l1869_cfd063d77a_0.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l1874_3c5f62cc84_27
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1872_ea13bd2ce0_15
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955(state, value_39, value_42)
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = _Cell(True)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        _roots.operands[0].append(value_45)
                                        return value_45
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_46 = local_t2p_l1874_3c5f62cc84_27
                                value_47 = value_46 + 1.0
                                local_t2p_l1874_3c5f62cc84_27 = value_47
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
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_48)
                _stmt_stack[-1].append(value_49)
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

_linked_fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993 = False
def fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993(state, local_t2p_l2011_a12269e2a2_0):
    "Generated function: fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993"
    global _linked_fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993 = True
    with state._heap.frame(state, (local_t2p_l2011_a12269e2a2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2011_a12269e2a2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Property description must be an object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_5)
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
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2012_bae27620fb_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2012_bae27620fb_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = [_Cell(item) for item in ("enumerable", "configurable", "value", "writable", "get", "set",)]
                        value_16 = _Vector(value_15, 6)
                        local_t2p_l2013_55024c2d40_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l2013_55024c2d40_16)
                    value_19 = value_18
                local_t2p_l2014_0259681da8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2014_0259681da8_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2015_5f0ad967f0_20 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2016_ca709060e8_21 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2017_f3861869a8_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l2017_f3861869a8_22
                            value_25 = local_t2p_l2014_0259681da8_19
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = local_t2p_l2014_0259681da8_19
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    value_34 = local_t2p_l2017_f3861869a8_22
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
                                    local_t2p_l2018_b7ee36701f_37 = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l2011_a12269e2a2_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l2018_b7ee36701f_37
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_41, value_43)
                                    value_45 = not (value_44)
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l2015_5f0ad967f0_20, local_t2p_l2016_ca709060e8_21, local_t2p_l2017_f3861869a8_22, local_t2p_l2018_b7ee36701f_37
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
                                        value_46()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l2011_a12269e2a2_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l2018_b7ee36701f_37
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_49, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l2019_15fb981a03_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_54 = local_t2p_l2018_b7ee36701f_37
                                    value_55 = value_54 == "get"
                                    value_56 = value_55
                                    if not value_55:
                                        value_57 = local_t2p_l2018_b7ee36701f_37
                                        value_58 = value_57 == "set"
                                        value_56 = value_58
                                    if value_56:
                                        def value_59():
                                            nonlocal local_t2p_l2015_5f0ad967f0_20, local_t2p_l2016_ca709060e8_21, local_t2p_l2017_f3861869a8_22, local_t2p_l2018_b7ee36701f_37
                                            with _roots.heap.statement_context:
                                                value_60 = local_t2p_l2019_15fb981a03_52.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                                                value_62 = value_61 != 0
                                                value_63 = value_62
                                                if value_62:
                                                    value_64 = local_t2p_l2019_15fb981a03_52.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_66)
                                                    value_68 = not (value_67)
                                                    value_63 = value_68
                                                if value_63:
                                                    with _roots.heap.statement_context:
                                                        value_69 = local_t2p_l2018_b7ee36701f_37
                                                        value_70 = value_69 == "get"
                                                        if value_70:
                                                            value_71 = "Getter must be a function"
                                                        else:
                                                            value_71 = "Setter must be a function"
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        _roots.operands[0].append(value_73)
                                                        return (value_73,)
                                                else:
                                                    pass
                                            try:
                                                local_t2p_l2016_ca709060e8_21 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_59()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_74():
                                            nonlocal local_t2p_l2015_5f0ad967f0_20, local_t2p_l2016_ca709060e8_21, local_t2p_l2017_f3861869a8_22, local_t2p_l2018_b7ee36701f_37
                                            with _roots.heap.statement_context:
                                                value_75 = local_t2p_l2018_b7ee36701f_37
                                                value_76 = value_75 == "value"
                                                value_77 = value_76
                                                if not value_76:
                                                    value_78 = local_t2p_l2018_b7ee36701f_37
                                                    value_79 = value_78 == "writable"
                                                    value_77 = value_79
                                                if value_77:
                                                    try:
                                                        local_t2p_l2015_5f0ad967f0_20 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_74()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l2018_b7ee36701f_37
                                    value_81 = value_80 == "enumerable"
                                    value_82 = value_81
                                    if not value_81:
                                        value_83 = local_t2p_l2018_b7ee36701f_37
                                        value_84 = value_83 == "configurable"
                                        value_82 = value_84
                                    value_85 = value_82
                                    if not value_82:
                                        value_86 = local_t2p_l2018_b7ee36701f_37
                                        value_87 = value_86 == "writable"
                                        value_85 = value_87
                                    if value_85:
                                        def value_88():
                                            nonlocal local_t2p_l2015_5f0ad967f0_20, local_t2p_l2016_ca709060e8_21, local_t2p_l2017_f3861869a8_22, local_t2p_l2018_b7ee36701f_37
                                            _stmt_stack.append([])
                                            try:
                                                value_89 = local_t2p_l2019_15fb981a03_52.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_91)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_93)
                                                _stmt_stack[-1].append(value_94)
                                                local_t2p_l2019_15fb981a03_52.value = _storage._store_37f69ecb266d05(local_t2p_l2019_15fb981a03_52.value, value_94)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_88()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l2012_bae27620fb_13
                                    value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l2018_b7ee36701f_37
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l2019_15fb981a03_52.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_97, value_99, value_102)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_104 = local_t2p_l2017_f3861869a8_22
                                value_105 = value_104 + 1.0
                                local_t2p_l2017_f3861869a8_22 = value_105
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
                value_106 = local_t2p_l2015_5f0ad967f0_20
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l2016_ca709060e8_21
                    value_107 = value_108
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_109 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_109)
                        _stmt_stack[-1].append(value_110)
                        _roots.operands[0].append(value_110)
                        return value_110
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_111 = local_t2p_l2012_bae27620fb_13
                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                _roots.operands[0].append(value_112)
                return value_112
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

_linked_fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9 = False
def fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9"
    global _linked_fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9 = True
    with state._heap.frame(state, (local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2071_b6da5a1728_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2072_1a51a01082_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2072_1a51a01082_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2072_1a51a01082_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.deleteProperty called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l2072_1a51a01082_6
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2071_b6da5a1728_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_15, value_22, value_23)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_25)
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

_linked_fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e = False
def fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e(state, local_t2p_l2157_93a8b1c3f5_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e"
    global _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e, unit_232313f05355, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_proxyPreventExtensions_17_8b0cf2340e = True
    with state._heap.frame(state, (local_t2p_l2157_93a8b1c3f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2157_93a8b1c3f5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("preventExtensions")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e(state, value_7)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72 = False
def fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_184466____8d230f6a72 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("length")
                _stmt_stack[-1].append(value_3)
                value_4 = 0.0
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185715____f740009824 = False
def fn_t2p_rt_core_ts_t2p_top_185715____f740009824(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185715____f740009824"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185715____f740009824, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185715____f740009824:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185715____f740009824 = True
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
                value_3 = _Cell("forEach")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayForEach_145249____0bedd42ea1), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73 = False
def fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73 = True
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
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9 = False
def fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9 = True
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
                value_3 = _Cell("includes")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIncludes_115546____48691ab996), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569 = False
def fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186760____287c9c7569 = True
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
                value_3 = _Cell("substring")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15), (state, ))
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

_linked_fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1 = False
def fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, local_t2p_l2200_6ccf5f0f22_0, local_t2p_l2201_f1a41e2beb_1, local_t2p_l2202_b1dbdc3107_2):
    "Generated function: fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1"
    global _linked_fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1 = True
    with state._heap.frame(state, (local_t2p_l2200_6ccf5f0f22_0, local_t2p_l2201_f1a41e2beb_1, local_t2p_l2202_b1dbdc3107_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2202_b1dbdc3107_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l2200_6ccf5f0f22_0.get()
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        value_10 = local_t2p_l2201_f1a41e2beb_1.get()
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(value_9, 0.0, value_10, False)
                        local_t2p_l2203_03124d8564_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l2203_03124d8564_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(27, [value_15])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_19)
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

_linked_fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f = False
def fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f(state, local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1):
    "Generated function: fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f"
    global _linked_fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f = True
    with state._heap.frame(state, (local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2209_153e489c1a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("array-values")
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_7, value_8, value_10)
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

_linked_fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25 = False
def fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25(state, local_t2p_l2241_fc2f39dc5b_0, local_t2p_l2242_5801068fa5_1):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25"
    global _linked_fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25 = True
    with state._heap.frame(state, (local_t2p_l2241_fc2f39dc5b_0, local_t2p_l2242_5801068fa5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2241_fc2f39dc5b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("String")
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

_linked_fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef = False
def fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef(state, local_t2p_l2348_bc727b0b5f_0, local_t2p_l2349_f13839ddf0_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef"
    global _linked_fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_collectionErrorDataString_4e709479ef = True
    with state._heap.frame(state, (local_t2p_l2348_bc727b0b5f_0, local_t2p_l2349_f13839ddf0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2348_bc727b0b5f_0.get()
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                local_t2p_l2350_da6fda5d85_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_6 = local_t2p_l2350_da6fda5d85_4.get()
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, None)
                        value_8 = value_7 == 6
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
                                value_10 = local_t2p_l2350_da6fda5d85_4.get()
                                if value_10.tag != 6:
                                    raise PortableFault(1, None)
                                value_11 = value_10._read(0)
                                local_t2p_l2351_6554d40a5d_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l2351_6554d40a5d_11)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l2351_6554d40a5d_11
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                                _stmt_stack[-1].append(value_15)
                                value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                                value_18 = value_17 != 0
                                value_19 = value_18
                                if value_18:
                                    value_20 = local_t2p_l2351_6554d40a5d_11
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                                    _stmt_stack[-1].append(value_22)
                                    value_24 = _storage._read_tag_798546d244897c(value_22, _stmt_stack[-1])
                                    value_25 = value_24 != 12
                                    value_19 = value_25
                                if value_19:
                                    _stmt_stack.append([])
                                    try:
                                        value_26 = _Cell("t2p: collection Error diagnostics need ordinary prototype data")
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                                        _stmt_stack[-1].append(value_27)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l2351_6554d40a5d_11
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l2349_f13839ddf0_1.get()
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_29, value_31)
                                local_t2p_l2352_17d3714f0e_32 = value_32
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_34 = local_t2p_l2352_17d3714f0e_32
                                value_35 = value_34 >= 0.0
                                if value_35:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_36 = local_t2p_l2351_6554d40a5d_11
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = local_t2p_l2352_17d3714f0e_32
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
                                            local_t2p_l2353_543e622721_43 = value_43
                                            _roots.scopes[-1].append(local_t2p_l2353_543e622721_43)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_45 = local_t2p_l2353_543e622721_43
                                            if value_45 is None:
                                                raise PortableFault(1, None)
                                            value_46 = value_45.get()
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                                            if value_47:
                                                def value_48():
                                                    nonlocal local_t2p_l2352_17d3714f0e_32
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                _forwarded = value_48()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l2351_6554d40a5d_11
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l2353_543e622721_43
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, value_50, value_52)
                                            _stmt_stack[-1].append(value_53)
                                            local_t2p_l2354_660a0812e7_53 = value_53
                                            _roots.scopes[-1].append(local_t2p_l2354_660a0812e7_53)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_55 = local_t2p_l2354_660a0812e7_53
                                            value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                                            value_57 = value_56 == 4
                                            if value_57:
                                                value_59 = local_t2p_l2354_660a0812e7_53
                                                if value_59.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59._read(0)
                                                value_58 = value_60
                                            else:
                                                value_58 = ""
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
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l2351_6554d40a5d_11
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_62)
                                _stmt_stack[-1].append(value_63)
                                local_t2p_l2350_da6fda5d85_4.value = _storage._store_37f69ecb266d05(local_t2p_l2350_da6fda5d85_4.value, value_63)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5 = False
def fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5"
    global _linked_fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakMapClass_213342____d54ab04fc5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36.value, value_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_6 = state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36.get()
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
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

_linked_fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3 = False
def fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3(state, local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3"
    global _linked_fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3 = True
    with state._heap.frame(state, (local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2403_13502bb314_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2404_3c43f612dd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b(state, value_5, value_8)
                local_t2p_l2406_fa14c38769_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2406_fa14c38769_9
                value_12 = value_11 >= 0.0
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l2403_13502bb314_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_14 = value_18
                        except PortableFault as value_19:
                            value_13 = value_19
                            value_14 = None
                        value_20 = local_t2p_l2406_fa14c38769_9
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        value_23 = local_t2p_l2405_4b627aeded_2.get()
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        if value_13 is not None:
                            raise value_13
                        if value_22 < 0 or value_22 >= len(value_14.cells):
                            raise PortableFault(1, None)
                        value_14.cells[value_22].value = _storage._store_37f69ecb266d05(value_14.cells[value_22].value, value_24)
                    finally:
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
                value_25 = local_t2p_l2403_13502bb314_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2404_3c43f612dd_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_normalizeKey_214001____5c8cd83a99(state, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_32))
                    value_34 = len(value_28.cells)
                    value_28.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_28.capacity != value_33:
                        value_28.owner = object()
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
                value_35 = local_t2p_l2403_13502bb314_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2405_4b627aeded_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = value_38.capacity
                try:
                    value_38.cells.append(_Cell(value_40))
                    value_42 = len(value_38.cells)
                    value_38.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                    if value_38.capacity != value_41:
                        value_38.owner = object()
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
                value_43 = local_t2p_l2403_13502bb314_0.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = value_46.capacity
                try:
                    value_46.cells.append(_Cell(True))
                    value_48 = len(value_46.cells)
                    value_46.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                    if value_46.capacity != value_47:
                        value_46.owner = object()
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
                value_49 = None
                try:
                    value_51 = local_t2p_l2403_13502bb314_0.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l2403_13502bb314_0.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                value_57 = value_56 + 1.0
                if value_49 is not None:
                    raise value_49
                value_50._cell(3).value = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19 = False
def fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19(state, local_t2p_l2439_76ef112ef2_0, local_t2p_l2440_51d05a4ade_1):
    "Generated function: fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19"
    global _linked_fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapKeys_217468____ccdd9f2e19 = True
    with state._heap.frame(state, (local_t2p_l2439_76ef112ef2_0, local_t2p_l2440_51d05a4ade_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2439_76ef112ef2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("keys")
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
                value_8 = local_t2p_l2439_76ef112ef2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("map-keys")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554 = False
def fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554(state, local_t2p_l2514_d404c8bb22_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554"
    global _linked_fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554 = True
    with state._heap.frame(state, (local_t2p_l2514_d404c8bb22_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2514_d404c8bb22_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2514_d404c8bb22_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l2515_c880718888_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2515_c880718888_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2515_c880718888_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 28
                            if value_14:
                                try:
                                    value_15 = local_t2p_l2515_c880718888_9
                                    if value_15.tag != 28:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[0].get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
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

def fn_t2p_rt_core_ts_insertAt_233953____a450ea2b60(state, local_t2p_l2602_68ee85f8b3_0, local_t2p_l2603_084089738a_1, local_t2p_l2604_3f0dd93e69_2, local_t2p_l2605_62ffa0b13a_3, local_t2p_l2606_482246a2f6_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_insertAt_233953____a450ea2b60"
    with state._heap.frame(state, (local_t2p_l2602_68ee85f8b3_0, local_t2p_l2603_084089738a_1, local_t2p_l2604_3f0dd93e69_2, local_t2p_l2605_62ffa0b13a_3, local_t2p_l2606_482246a2f6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2602_68ee85f8b3_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2605_62ffa0b13a_3.get()
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
                value_11 = local_t2p_l2603_084089738a_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2606_482246a2f6_4.get()
                value_14 = value_12.capacity
                try:
                    value_12.cells.append(_Cell(value_13))
                    value_15 = len(value_12.cells)
                    value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                    if value_12.capacity != value_14:
                        value_12.owner = object()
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
                try:
                    value_16 = local_t2p_l2602_68ee85f8b3_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_20 - 1.0
                    local_t2p_l2607_9cdcf8c05f_21 = value_21
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2607_9cdcf8c05f_21
                            value_24 = local_t2p_l2604_3f0dd93e69_2.get()
                            value_25 = value_23 > value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = None
                                try:
                                    value_29 = local_t2p_l2602_68ee85f8b3_0.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_28 = value_30
                                except PortableFault as value_31:
                                    value_27 = value_31
                                    value_28 = None
                                value_32 = local_t2p_l2607_9cdcf8c05f_21
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = local_t2p_l2602_68ee85f8b3_0.get()
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = local_t2p_l2607_9cdcf8c05f_21
                                value_38 = value_37 - 1.0
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_36.cells[value_40].get()
                                if value_27 is not None:
                                    raise value_27
                                if value_34 < 0 or value_34 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_28.cells[value_34].value = value_41
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_42 = None
                                try:
                                    value_44 = local_t2p_l2603_084089738a_1.get()
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_43 = value_45
                                except PortableFault as value_46:
                                    value_42 = value_46
                                    value_43 = None
                                value_47 = local_t2p_l2607_9cdcf8c05f_21
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                value_50 = local_t2p_l2603_084089738a_1.get()
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l2607_9cdcf8c05f_21
                                value_53 = value_52 - 1.0
                                value_54 = value_53
                                if math.isnan(value_54):
                                    value_54 = 0
                                elif math.isinf(value_54):
                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                else:
                                    value_54 = int(value_54)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                if value_55 < 0 or value_55 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_56 = value_51.cells[value_55].get()
                                if value_42 is not None:
                                    raise value_42
                                if value_49 < 0 or value_49 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_43.cells[value_49].value = value_56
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
                                value_57 = local_t2p_l2607_9cdcf8c05f_21
                                value_58 = value_57 - 1.0
                                local_t2p_l2607_9cdcf8c05f_21 = value_58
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
                value_59 = None
                try:
                    value_61 = local_t2p_l2602_68ee85f8b3_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = local_t2p_l2604_3f0dd93e69_2.get()
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = local_t2p_l2605_62ffa0b13a_3.get()
                if value_59 is not None:
                    raise value_59
                if value_66 < 0 or value_66 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_60.cells[value_66].value = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l2603_084089738a_1.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                value_73 = local_t2p_l2604_3f0dd93e69_2.get()
                value_74 = value_73
                if math.isnan(value_74):
                    value_74 = 0
                elif math.isinf(value_74):
                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                else:
                    value_74 = int(value_74)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = local_t2p_l2606_482246a2f6_4.get()
                if value_68 is not None:
                    raise value_68
                if value_75 < 0 or value_75 >= len(value_69.cells):
                    raise PortableFault(1, None)
                value_69.cells[value_75].value = value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16 = False
def fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16(state, local_t2p_l2617_1742403929_0, local_t2p_l2618_c3eb5c4157_1):
    "Generated function: fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16"
    global _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16 = True
    with state._heap.frame(state, (local_t2p_l2617_1742403929_0, local_t2p_l2618_c3eb5c4157_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2618_c3eb5c4157_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2619_66cc41cc57_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2619_66cc41cc57_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2618_c3eb5c4157_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2620_8127273fb5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2620_8127273fb5_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2619_66cc41cc57_6
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 6
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Reflect.setPrototypeOf called on non-object")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_16)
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
                value_18 = local_t2p_l2620_8127273fb5_11
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 6
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l2620_8127273fb5_11
                    value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                    value_24 = value_23 != 1
                    value_21 = value_24
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2620_8127273fb5_11
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0(state, value_27)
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
                value_29 = local_t2p_l2619_66cc41cc57_6
                if value_29.tag != 6:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                _stmt_stack[-1].append(value_32)
                value_34 = _storage._read_tag_798546d244897c(value_32, _stmt_stack[-1])
                value_35 = value_34 == 1
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2619_66cc41cc57_6
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2620_8127273fb5_11
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e(state, value_38, value_41)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_43)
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
                value_45 = local_t2p_l2619_66cc41cc57_6
                if value_45.tag != 6:
                    raise PortableFault(1, None)
                value_46 = value_45._read(0)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l2620_8127273fb5_11
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_49, value_52)
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_54)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l2619_66cc41cc57_6
                if value_56.tag != 6:
                    raise PortableFault(1, None)
                value_57 = value_56._read(0)
                _stmt_stack[-1].append(value_57)
                value_58 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _reference_identity(value_57) == _reference_identity(value_58)
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l2619_66cc41cc57_6
                    if value_61.tag != 6:
                        raise PortableFault(1, None)
                    value_62 = value_61._read(0)
                    _stmt_stack[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = (value_63._fields[5].get() if value_63._addressed & (1 << 5) else value_63._fields[5])
                    _stmt_stack[-1].append(value_64)
                    value_66 = _storage._read_tag_798546d244897c(value_64, _stmt_stack[-1])
                    value_67 = value_66 == 33
                    value_60 = value_67
                value_68 = value_60
                if not value_60:
                    value_69 = local_t2p_l2619_66cc41cc57_6
                    if value_69.tag != 6:
                        raise PortableFault(1, None)
                    value_70 = value_69._read(0)
                    _stmt_stack[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
                    _stmt_stack[-1].append(value_72)
                    value_74 = _storage._read_tag_798546d244897c(value_72, _stmt_stack[-1])
                    value_75 = value_74 == 34
                    value_68 = value_75
                value_76 = value_68
                if not value_68:
                    value_77 = local_t2p_l2619_66cc41cc57_6
                    if value_77.tag != 6:
                        raise PortableFault(1, None)
                    value_78 = value_77._read(0)
                    _stmt_stack[-1].append(value_78)
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78.get()
                    _stmt_stack[-1].append(value_79)
                    value_80 = (value_79._fields[8].get() if value_79._addressed & (1 << 8) else value_79._fields[8])
                    value_81 = not (value_80)
                    value_76 = value_81
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        _roots.operands[0].append(value_83)
                        return value_83
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_84 = local_t2p_l2620_8127273fb5_11
                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                local_t2p_l2621_c967de8961_85 = _roots.bind(_Cell(value_85))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_87 = local_t2p_l2621_c967de8961_85.get()
                        value_88 = _storage._read_tag_37f69ecb266d05(value_87, None)
                        value_89 = value_88 == 6
                        value_90 = value_89
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_90:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l2621_c967de8961_85.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2619_66cc41cc57_6
                            value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_93, value_96)
                            if value_97:
                                _stmt_stack.append([])
                                try:
                                    value_98 = _Cell(False)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_98)
                                    _stmt_stack[-1].append(value_99)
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
                            value_100 = local_t2p_l2621_c967de8961_85.get()
                            _stmt_stack[-1].append(value_100)
                            if value_100.tag != 6:
                                raise PortableFault(1, None)
                            value_101 = value_100._read(0)
                            _stmt_stack[-1].append(value_101)
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = (value_102._fields[5].get() if value_102._addressed & (1 << 5) else value_102._fields[5])
                            _stmt_stack[-1].append(value_103)
                            value_105 = _storage._read_tag_798546d244897c(value_103, _stmt_stack[-1])
                            value_106 = value_105 == 1
                            if value_106:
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
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l2621_c967de8961_85.get()
                            _stmt_stack[-1].append(value_107)
                            if value_107.tag != 6:
                                raise PortableFault(1, None)
                            value_108 = value_107._read(0)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_109)
                            _stmt_stack[-1].append(value_110)
                            local_t2p_l2621_c967de8961_85.value = _storage._store_37f69ecb266d05(local_t2p_l2621_c967de8961_85.value, value_110)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_111 = None
                try:
                    value_113 = local_t2p_l2619_66cc41cc57_6
                    if value_113.tag != 6:
                        raise PortableFault(1, None)
                    value_114 = value_113._read(0)
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114.get()
                    value_112 = value_115
                except PortableFault as value_116:
                    value_111 = value_116
                    value_112 = None
                value_117 = local_t2p_l2620_8127273fb5_11
                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                if value_111 is not None:
                    raise value_111
                value_112._cell(0).value = _storage._store_37f69ecb266d05(value_112._cell(0).value, value_118)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = _Cell(True)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_119)
                _stmt_stack[-1].append(value_120)
                _roots.operands[0].append(value_120)
                return value_120
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d = False
def fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, local_t2p_l2809_0debf99127_0, local_t2p_l2810_ed32808df7_1):
    "Generated function: fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d"
    global _linked_fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d = True
    with state._heap.frame(state, (local_t2p_l2809_0debf99127_0, local_t2p_l2810_ed32808df7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2810_ed32808df7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2811_8f06773cca_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2811_8f06773cca_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2811_8f06773cca_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l2811_8f06773cca_6
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 == 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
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
                value_16 = local_t2p_l2811_8f06773cca_6
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 6
                if value_18:
                    try:
                        value_19 = local_t2p_l2811_8f06773cca_6
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[0].append(value_20)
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
                value_21 = local_t2p_l2811_8f06773cca_6
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 5
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l2811_8f06773cca_6
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [value_30])
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_27, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_34)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("t2p: Object constructor primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957 = False
def fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957(state, local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957"
    global _linked_fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957 = True
    with state._heap.frame(state, (local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2817_95189fc10e_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2817_95189fc10e_3)
                    value_6 = value_5
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2818_1ece93c328_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2816_2b9d7cce37_1.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 1.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l2816_2b9d7cce37_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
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
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                    value_23 = value_22 == 3
                    value_16 = value_23
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2816_2b9d7cce37_1.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = 0.0
                        if math.isnan(value_26):
                            value_26 = 0
                        elif math.isinf(value_26):
                            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                        else:
                            value_26 = int(value_26)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        if value_27 < 0 or value_27 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_28 = value_25.cells[value_27].get()
                        _stmt_stack[-1].append(value_28)
                        if value_28.tag != 3:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l2818_1ece93c328_8.value = _storage._store_37f69ecb266d05(local_t2p_l2818_1ece93c328_8.value, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l2819_d2f4277c5f_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l2819_d2f4277c5f_32)
                                value_35 = value_34
                            local_t2p_l2820_10ff7550bc_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2821_4a8e970189_36 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_38 = local_t2p_l2821_4a8e970189_36
                                        value_39 = local_t2p_l2816_2b9d7cce37_1.get()
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_41 = len(value_40.cells)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = float(value_42)
                                        value_44 = value_38 < value_43
                                        value_45 = value_44
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_45:
                                        break
                                    try:
                                        def value_46():
                                            nonlocal local_t2p_l2821_4a8e970189_36
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l2820_10ff7550bc_35.get()
                                                _stmt_stack[-1].append(value_47)
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l2816_2b9d7cce37_1.get()
                                                _stmt_stack[-1].append(value_49)
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l2821_4a8e970189_36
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
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = value_48.capacity
                                                try:
                                                    value_48.cells.append(_Cell(value_55))
                                                    value_57 = len(value_48.cells)
                                                    value_48.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                    if value_48.capacity != value_56:
                                                        value_48.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_46()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_58():
                                            nonlocal local_t2p_l2821_4a8e970189_36
                                            try:
                                                value_59 = local_t2p_l2821_4a8e970189_36
                                                value_60 = value_59 + 1.0
                                                local_t2p_l2821_4a8e970189_36 = value_60
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l2820_10ff7550bc_35.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_62)
                            _stmt_stack[-1].append(value_63)
                            local_t2p_l2818_1ece93c328_8.value = _storage._store_37f69ecb266d05(local_t2p_l2818_1ece93c328_8.value, value_63)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l2815_762c15c3b1_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                value_66 = value_65 == 6
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l2818_1ece93c328_8.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _storage._read_tag_37f69ecb266d05(value_68, _roots.operands[-1])
                    value_70 = value_69 == 6
                    value_67 = value_70
                if value_67:
                    try:
                        value_71 = None
                        try:
                            value_73 = local_t2p_l2815_762c15c3b1_0.get()
                            if value_73.tag != 6:
                                raise PortableFault(1, None)
                            value_74 = value_73._read(0)
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_72 = value_75
                        except PortableFault as value_76:
                            value_71 = value_76
                            value_72 = None
                        value_77 = local_t2p_l2818_1ece93c328_8.get()
                        if value_77.tag != 6:
                            raise PortableFault(1, None)
                        value_78 = value_77._read(0)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        value_80 = (value_79._fields[5].get() if value_79._addressed & (1 << 5) else value_79._fields[5])
                        value_81 = _storage._copy_798546d244897c(value_80, False)
                        if value_71 is not None:
                            raise value_71
                        value_72._cell(5).value = _storage._store_798546d244897c(value_72._cell(5).value, value_81)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_82 = local_t2p_l2815_762c15c3b1_0.get()
                        value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                        _roots.operands[0].append(value_83)
                        return value_83
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_84 = local_t2p_l2818_1ece93c328_8.get()
                value_85 = _storage._copy_37f69ecb266d05(value_84, False)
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

_linked_fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806 = False
def fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806"
    global _linked_fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Array")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayCall_261822____d276462ec4), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957, invoke, clone, state._function_code(fn_t2p_rt_core_ts_arrayConstruct_261362____5d9f9c5957), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l2824_d54d396d1b_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l2824_d54d396d1b_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2824_d54d396d1b_12
                            value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                            value_16 = value_15 == 6
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l2824_d54d396d1b_12
                                    if value_17.tag != 6:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("isArray")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayIsArray_257939____d14a680694(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayIsArray_257939____d14a680694, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayIsArray_257939____d14a680694), (state, ))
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
                                    value_25 = local_t2p_l2824_d54d396d1b_12
                                    if value_25.tag != 6:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("from")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFrom_258070____72b0abd623), (state, ))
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
                                    value_33 = local_t2p_l2824_d54d396d1b_12
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_35, value_36, value_40, value_41, value_42, value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_45 = local_t2p_l2824_d54d396d1b_12
                            value_46 = _storage._read_tag_37f69ecb266d05(value_45, _roots.operands[-1])
                            value_47 = value_46 == 6
                            if value_47:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l2824_d54d396d1b_12
                                    if value_48.tag != 6:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("Array")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_50, value_51)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_53 = local_t2p_l2824_d54d396d1b_12
                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                            state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.value, value_54)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l2824_d54d396d1b_12
                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, value_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_59 = state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.get()
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[0].append(value_60)
                return value_60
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

_linked_fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95 = False
def fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95"
    global _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_2792_e363beab95 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("parseFloat")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_10 = state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021 = False
def fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021"
    global _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd = False
def fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd = True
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
                value_3 = _Cell("Array.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e = False
def fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e(state):
    "Generated function: fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e"
    global _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_120_d21548b06e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521 = False
def fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23(state)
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

def fn_t2p_rt_core_ts_t2p_top_186440_done___ini_073df61739(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186440_done___ini_073df61739"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_186440____6cf4c9bf73(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a = False
def fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_187689____99852b723d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23 = False
def fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_292732_done___ini_4ce8b2cb23 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6 = False
def fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_292860____334d43f952(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6 = False
def fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_293049_done___ini_fa2cf79ab6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_187477_done___ini_d6b2ff781a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_188231_done___ini_25c608797a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapIteratorPrototype_1889_a37b023a57(state)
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
