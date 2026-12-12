# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899 = False
def fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899"
    global _linked_fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899 = True
    with state._heap.frame(state, (local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l729_b24802e782_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                value_6 = _storage._copy_8c7fb0d0e310fd(value_5, False)
                local_t2p_l731_e461b371ea_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l729_b24802e782_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                local_t2p_l732_e28acc78b3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l732_e28acc78b3_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l733_6213e045f8_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l731_e461b371ea_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_8c7fb0d0e310fd(value_18, _roots.operands[-1])
                value_20 = value_19 == 0
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l733_6213e045f8_16
                    value_23 = local_t2p_l731_e461b371ea_6.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23.tag != 1:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = len(value_25.cells)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    value_28 = float(value_27)
                    value_29 = value_28 * 2.0
                    value_30 = value_22 > value_29
                    value_21 = value_30
                if value_21:
                    with _roots.heap.scope_context:
                        try:
                            local_t2p_l734_5594816b35_30 = 16.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_32 = local_t2p_l734_5594816b35_30
                                    value_33 = local_t2p_l733_6213e045f8_16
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
                                    try:
                                        value_36 = local_t2p_l734_5594816b35_30
                                        value_37 = value_36 * 2.0
                                        local_t2p_l734_5594816b35_30 = value_37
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
                                    value_38 = _Vector([], 0)
                                    local_t2p_l735_f2e3b34d93_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = _roots.keep(local_t2p_l735_f2e3b34d93_38)
                                value_41 = value_40
                            local_t2p_l736_ceda6febf0_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l737_ae3796d40f_42 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_44 = local_t2p_l737_ae3796d40f_42
                                        value_45 = local_t2p_l734_5594816b35_30
                                        value_46 = value_44 < value_45
                                        value_47 = value_46
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_47:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l733_6213e045f8_16, local_t2p_l734_5594816b35_30, local_t2p_l737_ae3796d40f_42
                                            with _roots.heap.statement_context:
                                                value_49 = local_t2p_l736_ceda6febf0_41.get()
                                                _stmt_stack[-1].append(value_49)
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = -(1.0)
                                                value_52 = value_50.capacity
                                                try:
                                                    value_50.cells.append(_Cell(value_51))
                                                    value_53 = len(value_50.cells)
                                                    value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                                    if value_50.capacity != value_52:
                                                        value_50.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_48()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_54():
                                            nonlocal local_t2p_l733_6213e045f8_16, local_t2p_l734_5594816b35_30, local_t2p_l737_ae3796d40f_42
                                            try:
                                                value_55 = local_t2p_l737_ae3796d40f_42
                                                value_56 = value_55 + 1.0
                                                local_t2p_l737_ae3796d40f_42 = value_56
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_54()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l736_ceda6febf0_41.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                            _stmt_stack[-1].append(value_58)
                            with _roots.heap.scope_context:
                                try:
                                    value_59 = _Vector([], 0)
                                    local_t2p_l738_fd51c84d26_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l738_fd51c84d26_59)
                                value_62 = value_61
                            value_63 = value_62
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(1, (value_58, value_63,))
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l731_e461b371ea_6.value = _storage._store_8c7fb0d0e310fd(local_t2p_l731_e461b371ea_6.value, value_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_65 = None
                            try:
                                value_67 = local_t2p_l729_b24802e782_0.get()
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_66 = value_68
                            except PortableFault as value_69:
                                value_65 = value_69
                                value_66 = None
                            value_70 = local_t2p_l731_e461b371ea_6.get()
                            value_71 = _storage._copy_8c7fb0d0e310fd(value_70, False)
                            if value_65 is not None:
                                raise value_65
                            value_66._cell(4).value = _storage._store_8c7fb0d0e310fd(value_66._cell(4).value, value_71)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_72 = local_t2p_l731_e461b371ea_6.get()
                if value_72.tag != 1:
                    raise PortableFault(1, None)
                value_73 = value_72._read(0)
                local_t2p_l739_4aee615c49_73 = value_73
                _roots.scopes[-1].append(local_t2p_l739_4aee615c49_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_75 = local_t2p_l731_e461b371ea_6.get()
                if value_75.tag != 1:
                    raise PortableFault(1, None)
                value_76 = value_75._read(1)
                local_t2p_l740_230f100a43_76 = value_76
                _roots.scopes[-1].append(local_t2p_l740_230f100a43_76)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_78 = local_t2p_l739_4aee615c49_73
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = len(value_79.cells)
                value_81 = int(value_80) & ((1 << 64) - 1)
                value_82 = float(value_81)
                local_t2p_l741_e8080ec6eb_82 = value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_84 = local_t2p_l740_230f100a43_76
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    value_86 = len(value_85.cells)
                    value_87 = int(value_86) & ((1 << 64) - 1)
                    value_88 = float(value_87)
                    local_t2p_l742_10aee942ea_88 = value_88
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_90 = local_t2p_l742_10aee942ea_88
                            value_91 = local_t2p_l733_6213e045f8_16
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
                                value_94 = local_t2p_l732_e28acc78b3_10
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l742_10aee942ea_88
                                value_97 = value_96
                                if math.isnan(value_97):
                                    value_97 = 0
                                elif math.isinf(value_97):
                                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                else:
                                    value_97 = int(value_97)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                if value_98 < 0 or value_98 >= len(value_95.cells):
                                    raise PortableFault(1, None)
                                value_99 = value_95.cells[value_98].get()
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                _stmt_stack[-1].append(value_101)
                                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l741_e8080ec6eb_82
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_propertyHash_20788____6f2d63a35c(state, value_103, value_105)
                                value_107 = local_t2p_l741_e8080ec6eb_82
                                if value_107 == 0.0:
                                    value_108 = float('nan')
                                else:
                                    try:
                                        value_108 = math.fmod(value_106, value_107)
                                    except ValueError:
                                        value_108 = float('nan')
                                local_t2p_l743_aba8945b7f_108 = value_108
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_110 = local_t2p_l739_4aee615c49_73
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                value_112 = local_t2p_l743_aba8945b7f_108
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
                                local_t2p_l744_2ee26dfba0_115 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l744_2ee26dfba0_115
                                value_118 = value_117 < 0.0
                                if value_118:
                                    with _roots.heap.statement_context:
                                        value_119 = local_t2p_l740_230f100a43_76
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = local_t2p_l742_10aee942ea_88
                                        value_122 = value_120.capacity
                                        try:
                                            value_120.cells.append(_Cell(value_121))
                                            value_123 = len(value_120.cells)
                                            value_120.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                            if value_120.capacity != value_122:
                                                value_120.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    with _roots.heap.statement_context:
                                        value_124 = local_t2p_l740_230f100a43_76
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l740_230f100a43_76
                                        if value_126 is None:
                                            raise PortableFault(1, None)
                                        value_127 = value_126.get()
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l744_2ee26dfba0_115
                                        value_129 = value_128
                                        if math.isnan(value_129):
                                            value_129 = 0
                                        elif math.isinf(value_129):
                                            value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                        else:
                                            value_129 = int(value_129)
                                        value_130 = int(value_129) & ((1 << 64) - 1)
                                        if value_130 < 0 or value_130 >= len(value_127.cells):
                                            raise PortableFault(1, None)
                                        value_131 = value_127.cells[value_130].get()
                                        value_132 = value_125.capacity
                                        try:
                                            value_125.cells.append(_Cell(value_131))
                                            value_133 = len(value_125.cells)
                                            value_125.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                                            if value_125.capacity != value_132:
                                                value_125.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_134 = None
                                        try:
                                            value_136 = local_t2p_l740_230f100a43_76
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_135 = value_137
                                        except PortableFault as value_138:
                                            value_134 = value_138
                                            value_135 = None
                                        value_139 = local_t2p_l744_2ee26dfba0_115
                                        value_140 = value_139
                                        if math.isnan(value_140):
                                            value_140 = 0
                                        elif math.isinf(value_140):
                                            value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                        else:
                                            value_140 = int(value_140)
                                        value_141 = int(value_140) & ((1 << 64) - 1)
                                        value_142 = local_t2p_l742_10aee942ea_88
                                        if value_134 is not None:
                                            raise value_134
                                        if value_141 < 0 or value_141 >= len(value_135.cells):
                                            raise PortableFault(1, None)
                                        value_135.cells[value_141].value = value_142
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
                                value_143 = None
                                try:
                                    value_145 = local_t2p_l739_4aee615c49_73
                                    if value_145 is None:
                                        raise PortableFault(1, None)
                                    value_146 = value_145.get()
                                    value_144 = value_146
                                except PortableFault as value_147:
                                    value_143 = value_147
                                    value_144 = None
                                value_148 = local_t2p_l743_aba8945b7f_108
                                value_149 = value_148
                                if math.isnan(value_149):
                                    value_149 = 0
                                elif math.isinf(value_149):
                                    value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                else:
                                    value_149 = int(value_149)
                                value_150 = int(value_149) & ((1 << 64) - 1)
                                value_151 = local_t2p_l742_10aee942ea_88
                                if value_143 is not None:
                                    raise value_143
                                if value_150 < 0 or value_150 >= len(value_144.cells):
                                    raise PortableFault(1, None)
                                value_144.cells[value_150].value = value_151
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
                                value_152 = local_t2p_l742_10aee942ea_88
                                value_153 = value_152 + 1.0
                                local_t2p_l742_10aee942ea_88 = value_153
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
                value_154 = local_t2p_l739_4aee615c49_73
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l730_a369769739_1.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l741_e8080ec6eb_82
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_propertyHash_20788____6f2d63a35c(state, value_158, value_160)
                value_162 = local_t2p_l741_e8080ec6eb_82
                if value_162 == 0.0:
                    value_163 = float('nan')
                else:
                    try:
                        value_163 = math.fmod(value_161, value_162)
                    except ValueError:
                        value_163 = float('nan')
                value_164 = value_163
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                if value_165 < 0 or value_165 >= len(value_155.cells):
                    raise PortableFault(1, None)
                value_166 = value_155.cells[value_165].get()
                local_t2p_l745_f8b0d923a9_166 = value_166
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l745_f8b0d923a9_166
                value_169 = value_168 < 0.0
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
                value_171 = local_t2p_l740_230f100a43_76
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                value_173 = local_t2p_l745_f8b0d923a9_166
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
                local_t2p_l746_59fb67cb5d_176 = value_176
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
                            value_178 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_178:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_179 = local_t2p_l732_e28acc78b3_10
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_181 = local_t2p_l746_59fb67cb5d_176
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
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                                    value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                    local_t2p_l747_6887dac200_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l747_6887dac200_187)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l730_a369769739_1.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _storage._read_tag_37f69ecb266d05(value_189, _roots.operands[-1])
                                    value_191 = value_190 == 4
                                    value_192 = value_191
                                    if value_191:
                                        value_193 = local_t2p_l747_6887dac200_187
                                        value_194 = _storage._read_tag_37f69ecb266d05(value_193, _roots.operands[-1])
                                        value_195 = value_194 == 4
                                        value_192 = value_195
                                    value_196 = value_192
                                    if value_192:
                                        value_197 = local_t2p_l747_6887dac200_187
                                        if value_197.tag != 4:
                                            raise PortableFault(1, None)
                                        value_198 = value_197._read(0)
                                        value_199 = local_t2p_l730_a369769739_1.get()
                                        _stmt_stack[-1].append(value_199)
                                        if value_199.tag != 4:
                                            raise PortableFault(1, None)
                                        value_200 = value_199._read(0)
                                        value_201 = value_198 == value_200
                                        value_196 = value_201
                                    if value_196:
                                        def value_202():
                                            nonlocal local_t2p_l733_6213e045f8_16, local_t2p_l741_e8080ec6eb_82, local_t2p_l745_f8b0d923a9_166, local_t2p_l746_59fb67cb5d_176
                                            with _roots.heap.statement_context:
                                                value_203 = local_t2p_l746_59fb67cb5d_176
                                                return (value_203,)
                                        _forwarded = value_202()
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
                                    value_204 = local_t2p_l730_a369769739_1.get()
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _storage._read_tag_37f69ecb266d05(value_204, _roots.operands[-1])
                                    value_206 = value_205 == 5
                                    value_207 = value_206
                                    if value_206:
                                        value_208 = local_t2p_l747_6887dac200_187
                                        value_209 = _storage._read_tag_37f69ecb266d05(value_208, _roots.operands[-1])
                                        value_210 = value_209 == 5
                                        value_207 = value_210
                                    value_211 = value_207
                                    if value_207:
                                        value_212 = local_t2p_l747_6887dac200_187
                                        if value_212.tag != 5:
                                            raise PortableFault(1, None)
                                        value_213 = value_212._read(0)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = local_t2p_l730_a369769739_1.get()
                                        _stmt_stack[-1].append(value_214)
                                        if value_214.tag != 5:
                                            raise PortableFault(1, None)
                                        value_215 = value_214._read(0)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _reference_identity(value_213) == _reference_identity(value_215)
                                        value_211 = value_216
                                    if value_211:
                                        def value_217():
                                            nonlocal local_t2p_l733_6213e045f8_16, local_t2p_l741_e8080ec6eb_82, local_t2p_l745_f8b0d923a9_166, local_t2p_l746_59fb67cb5d_176
                                            with _roots.heap.statement_context:
                                                value_218 = local_t2p_l746_59fb67cb5d_176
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
                                _stmt_stack.append([])
                                try:
                                    value_219 = local_t2p_l746_59fb67cb5d_176
                                    value_220 = local_t2p_l745_f8b0d923a9_166
                                    value_221 = value_219 == value_220
                                    if value_221:
                                        def value_222():
                                            nonlocal local_t2p_l733_6213e045f8_16, local_t2p_l741_e8080ec6eb_82, local_t2p_l745_f8b0d923a9_166, local_t2p_l746_59fb67cb5d_176
                                            with _roots.heap.statement_context:
                                                value_223 = -(1.0)
                                                return (value_223,)
                                        _forwarded = value_222()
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
                                    value_224 = local_t2p_l740_230f100a43_76
                                    if value_224 is None:
                                        raise PortableFault(1, None)
                                    value_225 = value_224.get()
                                    value_226 = local_t2p_l746_59fb67cb5d_176
                                    value_227 = value_226
                                    if math.isnan(value_227):
                                        value_227 = 0
                                    elif math.isinf(value_227):
                                        value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                                    else:
                                        value_227 = int(value_227)
                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                    if value_228 < 0 or value_228 >= len(value_225.cells):
                                        raise PortableFault(1, None)
                                    value_229 = value_225.cells[value_228].get()
                                    local_t2p_l746_59fb67cb5d_176 = value_229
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

def fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, local_t2p_l904_e7b9d7ae21_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333"
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.array_index(local_t2p_l904_e7b9d7ae21_0)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l904_e7b9d7ae21_0, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l904_e7b9d7ae21_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l904_e7b9d7ae21_0.get()
                value_3 = len(value_2)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                local_t2p_l905_9650a0a178_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l905_9650a0a178_5
                value_8 = value_7 == 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l905_9650a0a178_5
                    value_11 = value_10 > 10.0
                    value_9 = value_11
                if value_9:
                    try:
                        value_12 = -(1.0)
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l904_e7b9d7ae21_0.get()
                        value_14 = value_13.encode('utf-16-le')
                        def value_15(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_16 = value_15(value_14)
                        local_t2p_l906_90092b2cc7_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l906_90092b2cc7_16)
                    value_19 = value_18
                local_t2p_l907_a3437a993c_19 = value_19
                _roots.scopes[-1].append(local_t2p_l907_a3437a993c_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l907_a3437a993c_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = local_t2p_l905_9650a0a178_5
                value_27 = value_25 != value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l905_9650a0a178_5
                    value_30 = value_29 > 1.0
                    value_31 = value_30
                    if value_30:
                        value_32 = local_t2p_l907_a3437a993c_19
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 0.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        value_37 = value_36 == 48.0
                        value_31 = value_37
                    value_28 = value_31
                if value_28:
                    try:
                        value_38 = -(1.0)
                        return value_38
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
                local_t2p_l908_7db36b2428_38 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l909_909fbe256a_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_41 = local_t2p_l909_909fbe256a_39
                            value_42 = local_t2p_l905_9650a0a178_5
                            value_43 = value_41 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l907_a3437a993c_19
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l909_909fbe256a_39
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                    raise PortableFault(1, None)
                                value_50 = value_46.cells[value_49].get()
                                value_51 = value_50 - 48.0
                                local_t2p_l910_a5cac83124_51 = value_51
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l910_a5cac83124_51
                                value_54 = value_53 < 0.0
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l910_a5cac83124_51
                                    value_57 = value_56 > 9.0
                                    value_55 = value_57
                                if value_55:
                                    try:
                                        value_58 = -(1.0)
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
                            try:
                                value_59 = local_t2p_l908_7db36b2428_38
                                value_60 = value_59 * 10.0
                                value_61 = local_t2p_l910_a5cac83124_51
                                value_62 = value_60 + value_61
                                local_t2p_l908_7db36b2428_38 = value_62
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
                                value_63 = local_t2p_l909_909fbe256a_39
                                value_64 = value_63 + 1.0
                                local_t2p_l909_909fbe256a_39 = value_64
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
                value_65 = local_t2p_l908_7db36b2428_38
                value_66 = value_65 < 4294967295.0
                if value_66:
                    value_68 = local_t2p_l908_7db36b2428_38
                    value_67 = value_68
                else:
                    value_69 = -(1.0)
                    value_67 = value_69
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded = False
def fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded"
    global _linked_fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsSetIndex_45869____5092129ded = True
    with state._heap.frame(state, (local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l914_cc39e8f058_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l915_8f4ac80bf9_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberKey_53014____d1d5c8f1c8(state, value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l916_39a91f0ae6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_6, value_10, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e = False
def fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e"
    global _linked_fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e = True
    with state._heap.frame(state, (local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l917_2f1829726b_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_798546d244897c(value_6, False)
                local_t2p_l920_69fd72e8f7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l920_69fd72e8f7_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l920_69fd72e8f7_7
                value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                value_12 = value_11 != 3
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: missing array storage")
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
                value_15 = local_t2p_l918_0317907e44_1.get()
                value_16 = local_t2p_l920_69fd72e8f7_7
                if value_16.tag != 3:
                    raise PortableFault(1, None)
                value_17 = value_16.cells[0].get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_15 < value_21
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l920_69fd72e8f7_7
                    if value_24.tag != 3:
                        raise PortableFault(1, None)
                    value_25 = value_24.cells[1].get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_27 = local_t2p_l918_0317907e44_1.get()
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
                    value_23 = value_30
                local_t2p_l921_7b8cf40a5a_30 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l917_2f1829726b_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l918_0317907e44_1.get()
                        local_t2p_l922_ec6882db8b_34 = value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l922_ec6882db8b_34
                    value_37 = value_36 == 0.0
                    if value_37:
                        value_38 = "0"
                    else:
                        value_39 = local_t2p_l922_ec6882db8b_34
                        value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                        value_38 = value_40
                    value_41 = _roots.keep(value_38)
                value_42 = "" + value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_33, value_43)
                local_t2p_l923_8eaca52f49_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l921_7b8cf40a5a_30
                value_47 = value_46
                if value_46:
                    value_48 = local_t2p_l920_69fd72e8f7_7
                    if value_48.tag != 3:
                        raise PortableFault(1, None)
                    value_49 = value_48.cells[2].get()
                    _stmt_stack[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                    value_47 = value_51
                value_52 = value_47
                if not value_47:
                    value_53 = local_t2p_l923_8eaca52f49_44
                    value_54 = value_53 >= 0.0
                    value_55 = value_54
                    if value_54:
                        value_56 = local_t2p_l917_2f1829726b_0.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                        _stmt_stack[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l923_8eaca52f49_44
                        value_61 = value_60
                        if math.isnan(value_61):
                            value_61 = 0
                        elif math.isinf(value_61):
                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                        else:
                            value_61 = int(value_61)
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        if value_62 < 0 or value_62 >= len(value_59.cells):
                            raise PortableFault(1, None)
                        value_63 = value_59.cells[value_62].get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = (value_64._fields[7].get() if value_64._addressed & (1 << 7) else value_64._fields[7])
                        value_66 = not (value_65)
                        value_55 = value_66
                    value_52 = value_55
                if value_52:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_67 = local_t2p_l918_0317907e44_1.get()
                                local_t2p_l924_90476d8159_67 = value_67
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l924_90476d8159_67
                            value_70 = value_69 == 0.0
                            if value_70:
                                value_71 = "0"
                            else:
                                value_72 = local_t2p_l924_90476d8159_67
                                value_73 = _roots.keep(_t2p_float_text(value_72, 64, "Decimal"))
                                value_71 = value_73
                            value_74 = _roots.keep(value_71)
                        value_75 = "Cannot redefine property: " + value_74
                        value_76 = value_75 + ""
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_77)
                        _stmt_stack[-1].append(value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_79 = local_t2p_l918_0317907e44_1.get()
                value_80 = local_t2p_l920_69fd72e8f7_7
                if value_80.tag != 3:
                    raise PortableFault(1, None)
                value_81 = value_80.cells[2].get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                value_84 = value_79 >= value_83
                value_85 = value_84
                if value_84:
                    value_86 = local_t2p_l920_69fd72e8f7_7
                    if value_86.tag != 3:
                        raise PortableFault(1, None)
                    value_87 = value_86.cells[2].get()
                    _stmt_stack[-1].append(value_87)
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = (value_88._fields[4].get() if value_88._addressed & (1 << 4) else value_88._fields[4])
                    value_90 = not (value_89)
                    value_85 = value_90
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_91 = local_t2p_l918_0317907e44_1.get()
                                local_t2p_l925_62f5dd8f2e_91 = value_91
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = local_t2p_l925_62f5dd8f2e_91
                            value_94 = value_93 == 0.0
                            if value_94:
                                value_95 = "0"
                            else:
                                value_96 = local_t2p_l925_62f5dd8f2e_91
                                value_97 = _roots.keep(_t2p_float_text(value_96, 64, "Decimal"))
                                value_95 = value_97
                            value_98 = _roots.keep(value_95)
                        value_99 = "Cannot define property " + value_98
                        value_100 = value_99 + ", object is not extensible"
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_101)
                        _stmt_stack[-1].append(value_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_103 = local_t2p_l921_7b8cf40a5a_30
                value_104 = not (value_103)
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l923_8eaca52f49_44
                    value_107 = value_106 < 0.0
                    value_105 = value_107
                value_108 = value_105
                if value_105:
                    value_109 = local_t2p_l917_2f1829726b_0.get()
                    _stmt_stack[-1].append(value_109)
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _stmt_stack[-1].append(value_110)
                    value_111 = (value_110._fields[8].get() if value_110._addressed & (1 << 8) else value_110._fields[8])
                    value_112 = not (value_111)
                    value_108 = value_112
                if value_108:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_113 = local_t2p_l918_0317907e44_1.get()
                                local_t2p_l926_b296909323_113 = value_113
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_115 = local_t2p_l926_b296909323_113
                            value_116 = value_115 == 0.0
                            if value_116:
                                value_117 = "0"
                            else:
                                value_118 = local_t2p_l926_b296909323_113
                                value_119 = _roots.keep(_t2p_float_text(value_118, 64, "Decimal"))
                                value_117 = value_119
                            value_120 = _roots.keep(value_117)
                        value_121 = "Cannot define property " + value_120
                        value_122 = value_121 + ", object is not extensible"
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_123)
                        _stmt_stack[-1].append(value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_125 = local_t2p_l923_8eaca52f49_44
                value_126 = value_125 >= 0.0
                if value_126:
                    _stmt_stack.append([])
                    try:
                        value_127 = None
                        try:
                            value_129 = local_t2p_l917_2f1829726b_0.get()
                            _stmt_stack[-1].append(value_129)
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = (value_130._fields[3].get() if value_130._addressed & (1 << 3) else value_130._fields[3])
                            _stmt_stack[-1].append(value_131)
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            _stmt_stack[-1].append(value_132)
                            value_128 = value_132
                        except PortableFault as value_133:
                            value_127 = value_133
                            value_128 = None
                        value_134 = local_t2p_l923_8eaca52f49_44
                        value_135 = value_134
                        if math.isnan(value_135):
                            value_135 = 0
                        elif math.isinf(value_135):
                            value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                        else:
                            value_135 = int(value_135)
                        value_136 = int(value_135) & ((1 << 64) - 1)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_137 = local_t2p_l918_0317907e44_1.get()
                                        local_t2p_l927_7bd715d3ff_137 = value_137
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_139 = local_t2p_l927_7bd715d3ff_137
                                    value_140 = value_139 == 0.0
                                    if value_140:
                                        value_141 = "0"
                                    else:
                                        value_142 = local_t2p_l927_7bd715d3ff_137
                                        value_143 = _roots.keep(_t2p_float_text(value_142, 64, "Decimal"))
                                        value_141 = value_143
                                    value_144 = _roots.keep(value_141)
                                value_145 = "" + value_144
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = local_t2p_l919_656cf0cafa_2.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_147, value_149, value_150, value_151, False, True, True, True, ""))
                                local_t2p_l928_9ea648a8e3_152 = _roots.bind(_Cell(value_152))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_154 = _roots.keep(local_t2p_l928_9ea648a8e3_152)
                            value_155 = value_154
                        if value_127 is not None:
                            raise value_127
                        if value_136 < 0 or value_136 >= len(value_128.cells):
                            raise PortableFault(1, None)
                        value_128.cells[value_136].value = value_155
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_156 = local_t2p_l918_0317907e44_1.get()
                        value_157 = local_t2p_l920_69fd72e8f7_7
                        if value_157.tag != 3:
                            raise PortableFault(1, None)
                        value_158 = value_157.cells[0].get()
                        _stmt_stack[-1].append(value_158)
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = len(value_159.cells)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        value_162 = float(value_161)
                        value_163 = value_156 < value_162
                        if value_163:
                            try:
                                value_164 = None
                                try:
                                    value_166 = local_t2p_l920_69fd72e8f7_7
                                    if value_166.tag != 3:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.cells[0].get()
                                    if value_167 is None:
                                        raise PortableFault(1, None)
                                    value_168 = value_167.get()
                                    value_165 = value_168
                                except PortableFault as value_169:
                                    value_164 = value_169
                                    value_165 = None
                                value_170 = local_t2p_l918_0317907e44_1.get()
                                value_171 = value_170
                                if math.isnan(value_171):
                                    value_171 = 0
                                elif math.isinf(value_171):
                                    value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                else:
                                    value_171 = int(value_171)
                                value_172 = int(value_171) & ((1 << 64) - 1)
                                value_173 = local_t2p_l919_656cf0cafa_2.get()
                                value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                if value_164 is not None:
                                    raise value_164
                                if value_172 < 0 or value_172 >= len(value_165.cells):
                                    raise PortableFault(1, None)
                                value_165.cells[value_172].value = _storage._store_37f69ecb266d05(value_165.cells[value_172].value, value_174)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_175 = None
                                try:
                                    value_177 = local_t2p_l920_69fd72e8f7_7
                                    if value_177.tag != 3:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.cells[1].get()
                                    if value_178 is None:
                                        raise PortableFault(1, None)
                                    value_179 = value_178.get()
                                    value_176 = value_179
                                except PortableFault as value_180:
                                    value_175 = value_180
                                    value_176 = None
                                value_181 = local_t2p_l918_0317907e44_1.get()
                                value_182 = value_181
                                if math.isnan(value_182):
                                    value_182 = 0
                                elif math.isinf(value_182):
                                    value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                else:
                                    value_182 = int(value_182)
                                value_183 = int(value_182) & ((1 << 64) - 1)
                                if value_175 is not None:
                                    raise value_175
                                if value_183 < 0 or value_183 >= len(value_176.cells):
                                    raise PortableFault(1, None)
                                value_176.cells[value_183].value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_184 = local_t2p_l918_0317907e44_1.get()
                                value_185 = local_t2p_l920_69fd72e8f7_7
                                if value_185.tag != 3:
                                    raise PortableFault(1, None)
                                value_186 = value_185.cells[0].get()
                                _stmt_stack[-1].append(value_186)
                                if value_186 is None:
                                    raise PortableFault(1, None)
                                value_187 = value_186.get()
                                _stmt_stack[-1].append(value_187)
                                value_188 = len(value_187.cells)
                                value_189 = int(value_188) & ((1 << 64) - 1)
                                value_190 = float(value_189)
                                value_191 = value_184 == value_190
                                if value_191:
                                    _stmt_stack.append([])
                                    try:
                                        value_192 = local_t2p_l920_69fd72e8f7_7
                                        if value_192.tag != 3:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.cells[0].get()
                                        _stmt_stack[-1].append(value_193)
                                        if value_193 is None:
                                            raise PortableFault(1, None)
                                        value_194 = value_193.get()
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l919_656cf0cafa_2.get()
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = value_194.capacity
                                        try:
                                            value_194.cells.append(_Cell(value_196))
                                            value_198 = len(value_194.cells)
                                            value_194.capacity = value_197 if value_198 <= value_197 else max(value_198, max(1, value_197 * 2))
                                            if value_194.capacity != value_197:
                                                value_194.owner = object()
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
                                        value_199 = local_t2p_l920_69fd72e8f7_7
                                        if value_199.tag != 3:
                                            raise PortableFault(1, None)
                                        value_200 = value_199.cells[1].get()
                                        _stmt_stack[-1].append(value_200)
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = value_201.capacity
                                        try:
                                            value_201.cells.append(_Cell(True))
                                            value_203 = len(value_201.cells)
                                            value_201.capacity = value_202 if value_203 <= value_202 else max(value_203, max(1, value_202 * 2))
                                            if value_201.capacity != value_202:
                                                value_201.owner = object()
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
                                        value_204 = local_t2p_l917_2f1829726b_0.get()
                                        _stmt_stack[-1].append(value_204)
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = (value_205._fields[3].get() if value_205._addressed & (1 << 3) else value_205._fields[3])
                                        _stmt_stack[-1].append(value_206)
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        _stmt_stack[-1].append(value_207)
                                        def value_208():
                                            nonlocal local_t2p_l921_7b8cf40a5a_30, local_t2p_l923_8eaca52f49_44
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_209 = local_t2p_l918_0317907e44_1.get()
                                                            local_t2p_l929_04d031ed53_209 = value_209
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_211 = local_t2p_l929_04d031ed53_209
                                                        value_212 = value_211 == 0.0
                                                        if value_212:
                                                            value_213 = "0"
                                                        else:
                                                            value_214 = local_t2p_l929_04d031ed53_209
                                                            value_215 = _roots.keep(_t2p_float_text(value_214, 64, "Decimal"))
                                                            value_213 = value_215
                                                        value_216 = _roots.keep(value_213)
                                                    value_217 = "" + value_216
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = local_t2p_l919_656cf0cafa_2.get()
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_219, value_221, value_222, value_223, False, True, True, True, ""))
                                                    local_t2p_l930_8fc8a77fd2_224 = _roots.bind(_Cell(value_224))
                                                value_226 = _roots.keep(local_t2p_l930_8fc8a77fd2_224)
                                                value_227 = value_226
                                            return value_227
                                        value_228 = _roots.keep(value_208())
                                        value_229 = value_207.capacity
                                        try:
                                            value_207.cells.append(_Cell(value_228))
                                            value_230 = len(value_207.cells)
                                            value_207.capacity = value_229 if value_230 <= value_229 else max(value_230, max(1, value_229 * 2))
                                            if value_207.capacity != value_229:
                                                value_207.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
            _stmt_stack.append([])
            try:
                value_231 = local_t2p_l918_0317907e44_1.get()
                value_232 = local_t2p_l920_69fd72e8f7_7
                if value_232.tag != 3:
                    raise PortableFault(1, None)
                value_233 = value_232.cells[2].get()
                _stmt_stack[-1].append(value_233)
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233.get()
                _stmt_stack[-1].append(value_234)
                value_235 = (value_234._fields[0].get() if value_234._addressed & (1 << 0) else value_234._fields[0])
                value_236 = value_231 > value_235
                if value_236:
                    try:
                        value_237 = None
                        try:
                            value_239 = local_t2p_l920_69fd72e8f7_7
                            if value_239.tag != 3:
                                raise PortableFault(1, None)
                            value_240 = value_239.cells[2].get()
                            if value_240 is None:
                                raise PortableFault(1, None)
                            value_241 = value_240.get()
                            value_238 = value_241
                        except PortableFault as value_242:
                            value_237 = value_242
                            value_238 = None
                        if value_237 is not None:
                            raise value_237
                        value_238._cell(1).value = False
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
                value_243 = local_t2p_l918_0317907e44_1.get()
                value_244 = local_t2p_l920_69fd72e8f7_7
                if value_244.tag != 3:
                    raise PortableFault(1, None)
                value_245 = value_244.cells[2].get()
                _stmt_stack[-1].append(value_245)
                if value_245 is None:
                    raise PortableFault(1, None)
                value_246 = value_245.get()
                _stmt_stack[-1].append(value_246)
                value_247 = (value_246._fields[0].get() if value_246._addressed & (1 << 0) else value_246._fields[0])
                value_248 = value_243 >= value_247
                if value_248:
                    try:
                        value_249 = None
                        try:
                            value_251 = local_t2p_l920_69fd72e8f7_7
                            if value_251.tag != 3:
                                raise PortableFault(1, None)
                            value_252 = value_251.cells[2].get()
                            if value_252 is None:
                                raise PortableFault(1, None)
                            value_253 = value_252.get()
                            value_250 = value_253
                        except PortableFault as value_254:
                            value_249 = value_254
                            value_250 = None
                        value_255 = local_t2p_l918_0317907e44_1.get()
                        value_256 = value_255 + 1.0
                        if value_249 is not None:
                            raise value_249
                        value_250._cell(0).value = value_256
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543 = False
def fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543(state, local_t2p_l993_41c02d6681_0, local_t2p_l994_e408dcbc06_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_5418_c82814f543 = True
    with state._heap.frame(state, (local_t2p_l993_41c02d6681_0, local_t2p_l994_e408dcbc06_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l994_e408dcbc06_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l995_e0740b51c7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l995_e0740b51c7_6
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_10, value_11)
                local_t2p_l996_fe74c5e2ac_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l996_fe74c5e2ac_12
                        value_15 = value_14 >= 0.0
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
                            value_17 = local_t2p_l993_41c02d6681_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l995_e0740b51c7_6
                            value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l996_fe74c5e2ac_12
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_22, value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLiteralElement_540_9635d6bd7f(state, value_19, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l995_e0740b51c7_6
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l996_fe74c5e2ac_12
                            value_32 = value_31 + 1.0
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_30, value_33)
                            local_t2p_l996_fe74c5e2ac_12 = value_34
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87 = False
def fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, local_t2p_l1088_6ec90a5108_0, local_t2p_l1089_a8052eb324_1, local_t2p_l1090_04032e6ced_2, local_t2p_l1091_b2f5ec971b_3):
    "Generated function: fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87"
    global _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87 = True
    with state._heap.frame(state, (local_t2p_l1088_6ec90a5108_0, local_t2p_l1089_a8052eb324_1, local_t2p_l1090_04032e6ced_2, local_t2p_l1091_b2f5ec971b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1088_6ec90a5108_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1089_a8052eb324_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1090_04032e6ced_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1092_b1d9b8ff39_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1092_b1d9b8ff39_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1092_b1d9b8ff39_11
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 6
                if value_15:
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l1092_b1d9b8ff39_11
                            if value_18.tag != 6:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        value_22 = local_t2p_l1088_6ec90a5108_0.get()
                        value_23 = _Cell(value_22)
                        value_24 = local_t2p_l1090_04032e6ced_2.get()
                        value_25 = _Cell(value_24)
                        value_26 = local_t2p_l1091_b2f5ec971b_3.get()
                        value_27 = _Cell(value_26)
                        value_28 = _Cell("")
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_23, value_25, value_27, value_28])
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(5).value = _storage._store_798546d244897c(value_17._cell(5).value, value_29)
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
                value_30 = local_t2p_l1092_b1d9b8ff39_11
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24 = False
def fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24(state, local_t2p_l1121_bb05cbfa67_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24"
    global _linked_fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24, unit_232313f05355, unit_73e301235121, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24 = True
    with state._heap.frame(state, (local_t2p_l1121_bb05cbfa67_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1121_bb05cbfa67_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                value_5 = value_4
                if not value_4:
                    value_6 = state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = local_t2p_l1121_bb05cbfa67_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_10 = not (value_9)
                    value_5 = value_10
                if value_5:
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
                value_11 = local_t2p_l1121_bb05cbfa67_0.get()
                if value_11.tag != 6:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = _storage._copy_798546d244897c(value_14, False)
                local_t2p_l1122_b3c1f89f72_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1122_b3c1f89f72_15
                value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                value_20 = value_19 == 11
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1122_b3c1f89f72_15
                            if value_21.tag != 11:
                                raise PortableFault(1, None)
                            value_22 = value_21.cells[2].get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                            value_24 = value_23 == 6
                            if value_24:
                                value_26 = local_t2p_l1122_b3c1f89f72_15
                                if value_26.tag != 11:
                                    raise PortableFault(1, None)
                                value_27 = value_26.cells[2].get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_25 = value_28
                            else:
                                value_29 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_25 = value_31
                            local_t2p_l1123_ac5b5e871f_31 = value_25
                            _roots.scopes[-1].append(local_t2p_l1123_ac5b5e871f_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1121_bb05cbfa67_0.get()
                            _stmt_stack[-1].append(value_33)
                            if value_33.tag != 6:
                                raise PortableFault(1, None)
                            value_34 = value_33._read(0)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l1123_ac5b5e871f_31
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_37, value_40)
                            value_42 = not (value_41)
                            if value_42:
                                _stmt_stack.append([])
                                try:
                                    value_43 = _Cell("t2p: changed source superclass needs its dynamic constructor selection protocol")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_43)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090 = False
def fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090(state, local_t2p_l1127_4f25995696_0, local_t2p_l1128_a1f5f07b7e_1, local_t2p_l1129_24b8944fa4_2, local_t2p_l1130_1245eab668_3):
    "Generated function: fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090"
    global _linked_fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090 = True
    with state._heap.frame(state, (local_t2p_l1127_4f25995696_0, local_t2p_l1128_a1f5f07b7e_1, local_t2p_l1129_24b8944fa4_2, local_t2p_l1130_1245eab668_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1129_24b8944fa4_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 6
                if value_7:
                    value_9 = local_t2p_l1129_24b8944fa4_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                else:
                    value_11 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_12,))
                    _stmt_stack[-1].append(value_13)
                    value_8 = value_13
                local_t2p_l1131_ecf8788dfa_13 = value_8
                _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1131_ecf8788dfa_13
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1127_4f25995696_0.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1128_a1f5f07b7e_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1129_24b8944fa4_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(11, [value_19, value_21, value_24])
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_17, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = value_27
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_28,))
                _stmt_stack[-1].append(value_29)
                local_t2p_l1132_4570ac54ee_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1132_4570ac54ee_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1132_4570ac54ee_29
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("name")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1127_4f25995696_0.get()
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_38, value_39, value_40, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1132_4570ac54ee_29
                if value_43.tag != 6:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1130_1245eab668_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = value_47
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_45, value_46, value_50, value_51, value_52, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1130_1245eab668_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("constructor")
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1132_4570ac54ee_29
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_56, value_57, value_60, value_61, value_62, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_65 = local_t2p_l1132_4570ac54ee_29
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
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

def fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, local_t2p_l1209_2e2e786e38_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd"
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.is_callable(local_t2p_l1209_2e2e786e38_0)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1209_2e2e786e38_0, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1209_2e2e786e38_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1209_2e2e786e38_0.get()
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
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1209_2e2e786e38_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 1
                if value_11:
                    try:
                        value_12 = local_t2p_l1209_2e2e786e38_0.get()
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                        if value_15.tag != 1:
                            raise PortableFault(1, None)
                        value_16 = value_15.cells[0].get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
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
            try:
                value_19 = local_t2p_l1209_2e2e786e38_0.get()
                if value_19.tag != 6:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                value_24 = _storage._read_tag_798546d244897c(value_22, None)
                value_25 = value_24 == 6
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_27.tag != 6:
                        raise PortableFault(1, None)
                    value_28 = value_27._read(0)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                    value_32 = _storage._read_tag_798546d244897c(value_30, None)
                    value_33 = value_32 == 5
                    value_26 = value_33
                value_34 = value_26
                if not value_26:
                    value_35 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_35.tag != 6:
                        raise PortableFault(1, None)
                    value_36 = value_35._read(0)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                    value_40 = _storage._read_tag_798546d244897c(value_38, None)
                    value_41 = value_40 == 4
                    value_34 = value_41
                value_42 = value_34
                if not value_34:
                    value_43 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_43.tag != 6:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                    value_48 = _storage._read_tag_798546d244897c(value_46, None)
                    value_49 = value_48 == 7
                    value_42 = value_49
                value_50 = value_42
                if not value_42:
                    value_51 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_51.tag != 6:
                        raise PortableFault(1, None)
                    value_52 = value_51._read(0)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
                    value_56 = _storage._read_tag_798546d244897c(value_54, None)
                    value_57 = value_56 == 8
                    value_50 = value_57
                value_58 = value_50
                if not value_50:
                    value_59 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_59.tag != 6:
                        raise PortableFault(1, None)
                    value_60 = value_59._read(0)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                    value_64 = _storage._read_tag_798546d244897c(value_62, None)
                    value_65 = value_64 == 9
                    value_58 = value_65
                value_66 = value_58
                if not value_58:
                    value_67 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_67.tag != 6:
                        raise PortableFault(1, None)
                    value_68 = value_67._read(0)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                    value_72 = _storage._read_tag_798546d244897c(value_70, None)
                    value_73 = value_72 == 10
                    value_66 = value_73
                value_74 = value_66
                if not value_66:
                    value_75 = local_t2p_l1209_2e2e786e38_0.get()
                    if value_75.tag != 6:
                        raise PortableFault(1, None)
                    value_76 = value_75._read(0)
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    value_78 = (value_77._fields[5].get() if value_77._addressed & (1 << 5) else value_77._fields[5])
                    value_80 = _storage._read_tag_798546d244897c(value_78, None)
                    value_81 = value_80 == 11
                    value_74 = value_81
                return value_74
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

_linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e = False
def fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e(state):
    "Generated function: fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e"
    global _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_477cc2338fb90c(value_1, _roots.operands[-1])
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("ReferenceError")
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
                value_7 = state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("ReferenceError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_12 = state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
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

_linked_fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472 = False
def fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, local_t2p_l1245_da2743213b_0, local_t2p_l1246_5287da8115_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472"
    global _linked_fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472 = True
    with state._heap.frame(state, (local_t2p_l1245_da2743213b_0, local_t2p_l1246_5287da8115_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_3:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_4 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_4)
                                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = local_t2p_l1246_5287da8115_1.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, value_6, value_9)
                                if value_10:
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
                                value_11 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                                value_13 = value_12 == 1
                                value_14 = value_13
                                if not value_13:
                                    value_15 = local_t2p_l1245_da2743213b_0.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                                    value_17 = value_16 == 0
                                    value_14 = value_17
                                if value_14:
                                    try:
                                        value_18 = local_t2p_l1246_5287da8115_1.get()
                                        value_19 = _storage._read_tag_37f69ecb266d05(value_18, None)
                                        value_20 = value_19 == 1
                                        value_21 = value_20
                                        if not value_20:
                                            value_22 = local_t2p_l1246_5287da8115_1.get()
                                            value_23 = _storage._read_tag_37f69ecb266d05(value_22, None)
                                            value_24 = value_23 == 0
                                            value_21 = value_24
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
                                value_25 = local_t2p_l1246_5287da8115_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                                value_27 = value_26 == 1
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l1246_5287da8115_1.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                                    value_31 = value_30 == 0
                                    value_28 = value_31
                                if value_28:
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
                                value_32 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._read_tag_37f69ecb266d05(value_32, _roots.operands[-1])
                                value_34 = value_33 == 2
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_35 = local_t2p_l1245_da2743213b_0.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35.tag != 2:
                                            raise PortableFault(1, None)
                                        value_36 = value_35._read(0)
                                        if value_36:
                                            value_37 = 1.0
                                        else:
                                            value_37 = 0.0
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        local_t2p_l1245_da2743213b_0.value = _storage._store_37f69ecb266d05(local_t2p_l1245_da2743213b_0.value, value_39)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l1246_5287da8115_1.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                                value_42 = value_41 == 2
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_43 = local_t2p_l1246_5287da8115_1.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43.tag != 2:
                                            raise PortableFault(1, None)
                                        value_44 = value_43._read(0)
                                        if value_44:
                                            value_45 = 1.0
                                        else:
                                            value_45 = 0.0
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_46)
                                        _stmt_stack[-1].append(value_47)
                                        local_t2p_l1246_5287da8115_1.value = _storage._store_37f69ecb266d05(local_t2p_l1246_5287da8115_1.value, value_47)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                                value_50 = value_49 == 3
                                value_51 = value_50
                                if value_50:
                                    value_52 = local_t2p_l1246_5287da8115_1.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                                    value_54 = value_53 == 4
                                    value_51 = value_54
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l1246_5287da8115_1.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_57)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        local_t2p_l1246_5287da8115_1.value = _storage._store_37f69ecb266d05(local_t2p_l1246_5287da8115_1.value, value_60)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _storage._read_tag_37f69ecb266d05(value_61, _roots.operands[-1])
                                value_63 = value_62 == 4
                                value_64 = value_63
                                if value_63:
                                    value_65 = local_t2p_l1246_5287da8115_1.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _storage._read_tag_37f69ecb266d05(value_65, _roots.operands[-1])
                                    value_67 = value_66 == 3
                                    value_64 = value_67
                                if value_64:
                                    with _roots.heap.statement_context:
                                        value_68 = local_t2p_l1245_da2743213b_0.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_70)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_72)
                                        _stmt_stack[-1].append(value_73)
                                        local_t2p_l1245_da2743213b_0.value = _storage._store_37f69ecb266d05(local_t2p_l1245_da2743213b_0.value, value_73)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l1245_da2743213b_0.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _storage._read_tag_37f69ecb266d05(value_74, _roots.operands[-1])
                                value_76 = value_75 == 6
                                value_77 = value_76
                                if value_76:
                                    value_78 = local_t2p_l1246_5287da8115_1.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _storage._read_tag_37f69ecb266d05(value_78, _roots.operands[-1])
                                    value_80 = value_79 != 6
                                    value_77 = value_80
                                if value_77:
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l1245_da2743213b_0.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell("default")
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_83, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        local_t2p_l1245_da2743213b_0.value = _storage._store_37f69ecb266d05(local_t2p_l1245_da2743213b_0.value, value_85)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l1246_5287da8115_1.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = _storage._read_tag_37f69ecb266d05(value_86, _roots.operands[-1])
                                value_88 = value_87 == 6
                                value_89 = value_88
                                if value_88:
                                    value_90 = local_t2p_l1245_da2743213b_0.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _storage._read_tag_37f69ecb266d05(value_90, _roots.operands[-1])
                                    value_92 = value_91 != 6
                                    value_89 = value_92
                                if value_89:
                                    with _roots.heap.statement_context:
                                        value_93 = local_t2p_l1246_5287da8115_1.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell("default")
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_95, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        local_t2p_l1246_5287da8115_1.value = _storage._store_37f69ecb266d05(local_t2p_l1246_5287da8115_1.value, value_97)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1 = False
def fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1(state, local_t2p_l1273_f9a4ae6046_0, local_t2p_l1274_8901729a71_1):
    "Generated function: fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1"
    global _linked_fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolValueOf_93617____ef6e3399a1 = True
    with state._heap.frame(state, (local_t2p_l1273_f9a4ae6046_0, local_t2p_l1274_8901729a71_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1273_f9a4ae6046_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("valueOf")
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

_linked_fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c = False
def fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c(state, local_t2p_l1395_1bd7a035ca_0, local_t2p_l1396_0bf571c5f2_1):
    "Generated function: fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c"
    global _linked_fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c = True
    with state._heap.frame(state, (local_t2p_l1395_1bd7a035ca_0, local_t2p_l1396_0bf571c5f2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l1395_1bd7a035ca_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l1397_5bbd5d7212_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l1397_5bbd5d7212_6)
                    value_9 = value_8
                local_t2p_l1398_3ea74f2555_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1398_3ea74f2555_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1396_0bf571c5f2_1.get()
                value_12 = value_11 < 0.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l1396_0bf571c5f2_1.get()
                    value_15 = local_t2p_l1398_3ea74f2555_9
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_14 >= value_19
                    value_13 = value_20
                value_21 = value_13
                if not value_13:
                    value_22 = local_t2p_l1396_0bf571c5f2_1.get()
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isIntegral_45426____b4bb1d0623(state, value_23)
                    value_25 = not (value_24)
                    value_21 = value_25
                if value_21:
                    try:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l1398_3ea74f2555_9
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1396_0bf571c5f2_1.get()
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = local_t2p_l1396_0bf571c5f2_1.get()
                value_33 = value_32 + 1.0
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_31 < 0 or value_35 < value_31 or value_35 > len(value_28.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_36 = _roots.keep(bytearray())
                for value_37 in range(value_31, value_35):
                    value_38 = _roots.keep(value_28.cells[value_37].get())
                    if not (0 <= value_38 <= 65535) or int(value_38) != value_38:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_39 = int(value_38)
                    value_36.append(value_39 & 255)
                    value_36.append(value_39 >> 8)
                try:
                    value_40 = value_36.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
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

_linked_fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28 = False
def fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28(state, local_t2p_l1441_1104785d51_0, local_t2p_l1442_929abd217e_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28"
    global _linked_fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28 = True
    with state._heap.frame(state, (local_t2p_l1441_1104785d51_0, local_t2p_l1442_929abd217e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1441_1104785d51_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("charAt")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1443_15e02f24ea_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1443_15e02f24ea_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1442_929abd217e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_13)
                local_t2p_l1444_54e75e0d24_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1444_54e75e0d24_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l1444_54e75e0d24_14
                    value_20 = local_t2p_l1443_15e02f24ea_7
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
                    try:
                        value_26 = ""
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                        _roots.operands[0].append(value_27)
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
                value_28 = local_t2p_l1443_15e02f24ea_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1444_54e75e0d24_14
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1444_54e75e0d24_14
                value_33 = value_32 + 1.0
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_29, value_31, value_34)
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

_linked_fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0 = False
def fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0(state, local_t2p_l1660_fd26f1426b_0, local_t2p_l1661_52dbb4c987_1):
    "Generated function: fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0"
    global _linked_fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0 = True
    with state._heap.frame(state, (local_t2p_l1660_fd26f1426b_0, local_t2p_l1661_52dbb4c987_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: localeCompare (ICU collation) is not translated yet")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04 = False
def fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04(state, local_t2p_l1677_ab66f141b7_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04"
    global _linked_fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04 = True
    with state._heap.frame(state, (local_t2p_l1677_ab66f141b7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1677_ab66f141b7_0.get()
                value_3 = value_2 < 128.0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1677_ab66f141b7_0.get()
                        value_5 = value_4 >= 65.0
                        value_6 = value_5
                        if value_5:
                            value_7 = local_t2p_l1677_ab66f141b7_0.get()
                            value_8 = value_7 <= 90.0
                            value_6 = value_8
                        if value_6:
                            value_10 = local_t2p_l1677_ab66f141b7_0.get()
                            value_11 = value_10 + 32.0
                            value_9 = value_11
                        else:
                            value_12 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_13 = local_t2p_l1677_ab66f141b7_0.get()
                value_14 = value_13 < 256.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1677_ab66f141b7_0.get()
                        value_16 = value_15 >= 192.0
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l1677_ab66f141b7_0.get()
                            value_19 = value_18 <= 222.0
                            value_17 = value_19
                        value_20 = value_17
                        if value_17:
                            value_21 = local_t2p_l1677_ab66f141b7_0.get()
                            value_22 = value_21 != 215.0
                            value_20 = value_22
                        if value_20:
                            value_24 = local_t2p_l1677_ab66f141b7_0.get()
                            value_25 = value_24 + 32.0
                            value_23 = value_25
                        else:
                            value_26 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_27 = local_t2p_l1677_ab66f141b7_0.get()
                value_28 = value_27 < 384.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_32 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_34 = local_t2p_l1677_ab66f141b7_0.get()
                        value_35 = value_34 >= 256.0
                        value_36 = value_35
                        if value_35:
                            value_37 = local_t2p_l1677_ab66f141b7_0.get()
                            value_38 = value_37 <= 311.0
                            value_36 = value_38
                        value_39 = value_36
                        if not value_36:
                            value_40 = local_t2p_l1677_ab66f141b7_0.get()
                            value_41 = value_40 >= 330.0
                            value_42 = value_41
                            if value_41:
                                value_43 = local_t2p_l1677_ab66f141b7_0.get()
                                value_44 = value_43 <= 375.0
                                value_42 = value_44
                            value_39 = value_42
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l1677_ab66f141b7_0.get()
                                if 2.0 == 0.0:
                                    value_46 = float('nan')
                                else:
                                    try:
                                        value_46 = math.fmod(value_45, 2.0)
                                    except ValueError:
                                        value_46 = float('nan')
                                value_47 = value_46 == 0.0
                                if value_47:
                                    value_49 = local_t2p_l1677_ab66f141b7_0.get()
                                    value_50 = value_49 + 1.0
                                    value_48 = value_50
                                else:
                                    value_51 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_52 = local_t2p_l1677_ab66f141b7_0.get()
                        value_53 = value_52 >= 313.0
                        value_54 = value_53
                        if value_53:
                            value_55 = local_t2p_l1677_ab66f141b7_0.get()
                            value_56 = value_55 <= 328.0
                            value_54 = value_56
                        value_57 = value_54
                        if not value_54:
                            value_58 = local_t2p_l1677_ab66f141b7_0.get()
                            value_59 = value_58 >= 377.0
                            value_60 = value_59
                            if value_59:
                                value_61 = local_t2p_l1677_ab66f141b7_0.get()
                                value_62 = value_61 <= 382.0
                                value_60 = value_62
                            value_57 = value_60
                        if value_57:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l1677_ab66f141b7_0.get()
                                if 2.0 == 0.0:
                                    value_64 = float('nan')
                                else:
                                    try:
                                        value_64 = math.fmod(value_63, 2.0)
                                    except ValueError:
                                        value_64 = float('nan')
                                value_65 = value_64 == 1.0
                                if value_65:
                                    value_67 = local_t2p_l1677_ab66f141b7_0.get()
                                    value_68 = value_67 + 1.0
                                    value_66 = value_68
                                else:
                                    value_69 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_70 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_71 = local_t2p_l1677_ab66f141b7_0.get()
                value_72 = value_71 >= 902.0
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l1677_ab66f141b7_0.get()
                    value_75 = value_74 <= 974.0
                    value_73 = value_75
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1677_ab66f141b7_0.get()
                        value_77 = value_76 >= 913.0
                        value_78 = value_77
                        if value_77:
                            value_79 = local_t2p_l1677_ab66f141b7_0.get()
                            value_80 = value_79 <= 937.0
                            value_78 = value_80
                        value_81 = value_78
                        if value_78:
                            value_82 = local_t2p_l1677_ab66f141b7_0.get()
                            value_83 = value_82 != 930.0
                            value_81 = value_83
                        if value_81:
                            try:
                                value_84 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_86 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_88 = local_t2p_l1677_ab66f141b7_0.get()
                        value_89 = value_88 >= 904.0
                        value_90 = value_89
                        if value_89:
                            value_91 = local_t2p_l1677_ab66f141b7_0.get()
                            value_92 = value_91 <= 906.0
                            value_90 = value_92
                        if value_90:
                            try:
                                value_93 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_95 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_97 = local_t2p_l1677_ab66f141b7_0.get()
                        value_98 = value_97 == 910.0
                        value_99 = value_98
                        if not value_98:
                            value_100 = local_t2p_l1677_ab66f141b7_0.get()
                            value_101 = value_100 == 911.0
                            value_99 = value_101
                        if value_99:
                            try:
                                value_102 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_104 = local_t2p_l1677_ab66f141b7_0.get()
                        value_105 = value_104 == 938.0
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l1677_ab66f141b7_0.get()
                            value_108 = value_107 == 939.0
                            value_106 = value_108
                        if value_106:
                            try:
                                value_109 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_111 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_112 = local_t2p_l1677_ab66f141b7_0.get()
                value_113 = value_112 >= 1024.0
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l1677_ab66f141b7_0.get()
                    value_116 = value_115 <= 1327.0
                    value_114 = value_116
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l1677_ab66f141b7_0.get()
                        value_118 = value_117 >= 1040.0
                        value_119 = value_118
                        if value_118:
                            value_120 = local_t2p_l1677_ab66f141b7_0.get()
                            value_121 = value_120 <= 1071.0
                            value_119 = value_121
                        if value_119:
                            try:
                                value_122 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_124 = local_t2p_l1677_ab66f141b7_0.get()
                        value_125 = value_124 >= 1024.0
                        value_126 = value_125
                        if value_125:
                            value_127 = local_t2p_l1677_ab66f141b7_0.get()
                            value_128 = value_127 <= 1039.0
                            value_126 = value_128
                        if value_126:
                            try:
                                value_129 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_131 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_133 = local_t2p_l1677_ab66f141b7_0.get()
                        value_134 = value_133 >= 1120.0
                        value_135 = value_134
                        if value_134:
                            value_136 = local_t2p_l1677_ab66f141b7_0.get()
                            value_137 = value_136 <= 1153.0
                            value_135 = value_137
                        value_138 = value_135
                        if not value_135:
                            value_139 = local_t2p_l1677_ab66f141b7_0.get()
                            value_140 = value_139 >= 1162.0
                            value_141 = value_140
                            if value_140:
                                value_142 = local_t2p_l1677_ab66f141b7_0.get()
                                value_143 = value_142 <= 1215.0
                                value_141 = value_143
                            value_138 = value_141
                        value_144 = value_138
                        if not value_138:
                            value_145 = local_t2p_l1677_ab66f141b7_0.get()
                            value_146 = value_145 >= 1232.0
                            value_147 = value_146
                            if value_146:
                                value_148 = local_t2p_l1677_ab66f141b7_0.get()
                                value_149 = value_148 <= 1327.0
                                value_147 = value_149
                            value_144 = value_147
                        if value_144:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l1677_ab66f141b7_0.get()
                                if 2.0 == 0.0:
                                    value_151 = float('nan')
                                else:
                                    try:
                                        value_151 = math.fmod(value_150, 2.0)
                                    except ValueError:
                                        value_151 = float('nan')
                                value_152 = value_151 == 0.0
                                if value_152:
                                    value_154 = local_t2p_l1677_ab66f141b7_0.get()
                                    value_155 = value_154 + 1.0
                                    value_153 = value_155
                                else:
                                    value_156 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_157 = local_t2p_l1677_ab66f141b7_0.get()
                        value_158 = value_157 >= 1217.0
                        value_159 = value_158
                        if value_158:
                            value_160 = local_t2p_l1677_ab66f141b7_0.get()
                            value_161 = value_160 <= 1230.0
                            value_159 = value_161
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_162 = local_t2p_l1677_ab66f141b7_0.get()
                                if 2.0 == 0.0:
                                    value_163 = float('nan')
                                else:
                                    try:
                                        value_163 = math.fmod(value_162, 2.0)
                                    except ValueError:
                                        value_163 = float('nan')
                                value_164 = value_163 == 1.0
                                if value_164:
                                    value_166 = local_t2p_l1677_ab66f141b7_0.get()
                                    value_167 = value_166 + 1.0
                                    value_165 = value_167
                                else:
                                    value_168 = local_t2p_l1677_ab66f141b7_0.get()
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
                        value_169 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_170 = local_t2p_l1677_ab66f141b7_0.get()
                value_171 = value_170 >= 65313.0
                value_172 = value_171
                if value_171:
                    value_173 = local_t2p_l1677_ab66f141b7_0.get()
                    value_174 = value_173 <= 65338.0
                    value_172 = value_174
                if value_172:
                    try:
                        value_175 = local_t2p_l1677_ab66f141b7_0.get()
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
                value_177 = local_t2p_l1677_ab66f141b7_0.get()
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_de618a50001c.fn_t2p_rt_core_ts_caseNotYet_128830____d1927bbe16(state, value_178)
                if value_179:
                    value_181 = -(1.0)
                    value_180 = value_181
                else:
                    value_182 = local_t2p_l1677_ab66f141b7_0.get()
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

def fn_t2p_rt_core_ts_pushCodePoint_133234____94bf3d90ba(state, local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_pushCodePoint_133234____94bf3d90ba"
    with state._heap.frame(state, (local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1679_46fe852cfd_1.get()
                value_4 = value_3 >= 65536.0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1678_c6eacc41ab_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l1679_46fe852cfd_1.get()
                        value_8 = value_7 - 65536.0
                        value_9 = local_t2p_l1679_46fe852cfd_1.get()
                        value_10 = value_9 - 65536.0
                        if 1024.0 == 0.0:
                            value_11 = float('nan')
                        else:
                            try:
                                value_11 = math.fmod(value_10, 1024.0)
                            except ValueError:
                                value_11 = float('nan')
                        value_12 = value_8 - value_11
                        if 1024.0 == 0.0:
                            value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 1024.0))
                        else:
                            value_13 = value_12 / 1024.0
                        value_14 = 55296.0 + value_13
                        value_15 = value_6.capacity
                        try:
                            value_6.cells.append(_Cell(value_14))
                            value_16 = len(value_6.cells)
                            value_6.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                            if value_6.capacity != value_15:
                                value_6.owner = object()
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
                        value_17 = local_t2p_l1678_c6eacc41ab_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1679_46fe852cfd_1.get()
                        value_20 = value_19 - 65536.0
                        if 1024.0 == 0.0:
                            value_21 = float('nan')
                        else:
                            try:
                                value_21 = math.fmod(value_20, 1024.0)
                            except ValueError:
                                value_21 = float('nan')
                        value_22 = 56320.0 + value_21
                        value_23 = value_18.capacity
                        try:
                            value_18.cells.append(_Cell(value_22))
                            value_24 = len(value_18.cells)
                            value_18.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                            if value_18.capacity != value_23:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l1678_c6eacc41ab_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1679_46fe852cfd_1.get()
                        value_28 = value_26.capacity
                        try:
                            value_26.cells.append(_Cell(value_27))
                            value_29 = len(value_26.cells)
                            value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                            if value_26.capacity != value_28:
                                value_26.owner = object()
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

_linked_fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289 = False
def fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289(state, local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1):
    "Generated function: fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289"
    global _linked_fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289 = True
    with state._heap.frame(state, (local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1699_9ba02651eb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58(state, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce = False
def fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce(state, local_t2p_l2039_f8881fe749_0, local_t2p_l2040_d7a048bb7f_1, local_t2p_l2041_07167ea18e_2, local_t2p_l2042_9a17d679af_3, local_t2p_l2043_6d6c4dfcc7_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce"
    global _linked_fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce = True
    with state._heap.frame(state, (local_t2p_l2039_f8881fe749_0, local_t2p_l2040_d7a048bb7f_1, local_t2p_l2041_07167ea18e_2, local_t2p_l2042_9a17d679af_3, local_t2p_l2043_6d6c4dfcc7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2039_f8881fe749_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 6
                if value_8:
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
                value_9 = local_t2p_l2039_f8881fe749_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                _stmt_stack[-1].append(value_12)
                value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                value_15 = value_14 == 1
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2039_f8881fe749_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2040_d7a048bb7f_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2041_07167ea18e_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2042_9a17d679af_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l2043_6d6c4dfcc7_4.get()
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e(state, value_18, value_21, value_24, value_27, value_29)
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
                value_31 = local_t2p_l2039_f8881fe749_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ordinaryPropertyTarget_16_c53f4528d7(state, value_33)
                value_35 = not (value_34)
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("t2p: Reflect.set on this exotic target needs its native profile")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                        _stmt_stack[-1].append(value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l2039_f8881fe749_0.get()
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        value_42 = _Cell(value_41)
                        value_43 = local_t2p_l2040_d7a048bb7f_1.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        value_45 = _Cell(value_44)
                        value_46 = _Vector([value_42, value_45], 2)
                        local_t2p_l2044_452e0118f2_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l2044_452e0118f2_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_39, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l2045_ad1b40c91f_51 = value_51
                _roots.scopes[-1].append(local_t2p_l2045_ad1b40c91f_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l2045_ad1b40c91f_51
                value_54 = _storage._read_tag_37f69ecb266d05(value_53, _roots.operands[-1])
                value_55 = value_54 == 0
                if value_55:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2039_f8881fe749_0.get()
                            _stmt_stack[-1].append(value_56)
                            if value_56.tag != 6:
                                raise PortableFault(1, None)
                            value_57 = value_56._read(0)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_58)
                            _stmt_stack[-1].append(value_59)
                            local_t2p_l2046_ee3d8f2565_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l2046_ee3d8f2565_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l2046_ee3d8f2565_59
                            value_62 = _storage._read_tag_37f69ecb266d05(value_61, _roots.operands[-1])
                            value_63 = value_62 == 6
                            if value_63:
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l2046_ee3d8f2565_59
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l2040_d7a048bb7f_1.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l2041_07167ea18e_2.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l2042_9a17d679af_3.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l2043_6d6c4dfcc7_4.get()
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce(state, value_66, value_69, value_72, value_75, value_77)
                                    return value_78
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    with _roots.heap.statement_context:
                        value_79 = local_t2p_l2045_ad1b40c91f_51
                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("set")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_81, value_82)
                        value_84 = value_83
                        if not value_83:
                            value_85 = local_t2p_l2045_ad1b40c91f_51
                            value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("get")
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_87, value_88)
                            value_84 = value_89
                        if value_84:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l2045_ad1b40c91f_51
                                    value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("set")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l2047_e24c85f04c_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l2047_e24c85f04c_94)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_96 = local_t2p_l2047_e24c85f04c_94
                                    value_97 = _storage._read_tag_37f69ecb266d05(value_96, _roots.operands[-1])
                                    value_98 = value_97 == 0
                                    if value_98:
                                        def value_99():
                                            with _roots.heap.statement_context:
                                                value_100 = local_t2p_l2043_6d6c4dfcc7_4.get()
                                                if value_100:
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l2040_d7a048bb7f_1.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_103)
                                                        value_105 = "Cannot set property " + value_104
                                                        value_106 = value_105 + " of "
                                                        value_107 = local_t2p_l2042_9a17d679af_3.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_73e301235121.fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, value_109)
                                                        value_111 = value_106 + value_110
                                                        value_112 = value_111 + " which has only a getter"
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                return (False,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_99()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l2047_e24c85f04c_94
                                    value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l2042_9a17d679af_3.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_121 = local_t2p_l2041_07167ea18e_2.get()
                                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                            value_123 = _Cell(value_122)
                                            value_124 = _Vector([value_123], 1)
                                            local_t2p_l2048_d7dbde51e2_124 = _roots.bind(_Cell(value_124))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_126 = _roots.keep(local_t2p_l2048_d7dbde51e2_124)
                                        value_127 = value_126
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_117, value_120, value_128)
                                    _stmt_stack[-1].append(value_129)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        else:
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l2045_ad1b40c91f_51
                                value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell("writable")
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_132, value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_135)
                                value_137 = not (value_136)
                                if value_137:
                                    _stmt_stack.append([])
                                    try:
                                        value_138 = local_t2p_l2043_6d6c4dfcc7_4.get()
                                        if value_138:
                                            def value_139():
                                                _stmt_stack.append([])
                                                try:
                                                    value_140 = local_t2p_l2042_9a17d679af_3.get()
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = local_t2p_l2040_d7a048bb7f_1.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_142, value_145)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_139()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_147 = local_t2p_l2042_9a17d679af_3.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _storage._read_tag_37f69ecb266d05(value_147, _roots.operands[-1])
                value_149 = value_148 != 6
                if value_149:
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
                value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                with _roots.heap.scope_context:
                    try:
                        value_152 = local_t2p_l2042_9a17d679af_3.get()
                        value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                        value_154 = _Cell(value_153)
                        value_155 = local_t2p_l2040_d7a048bb7f_1.get()
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        value_157 = _Cell(value_156)
                        value_158 = _Vector([value_154, value_157], 2)
                        local_t2p_l2049_64bdd6372b_158 = _roots.bind(_Cell(value_158))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = _roots.keep(local_t2p_l2049_64bdd6372b_158)
                    value_161 = value_160
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_151, value_162)
                _stmt_stack[-1].append(value_163)
                local_t2p_l2050_4153e5699b_163 = value_163
                _roots.scopes[-1].append(local_t2p_l2050_4153e5699b_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_166, value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_170)
                _stmt_stack[-1].append(value_171)
                local_t2p_l2051_e7ca4a2013_171 = value_171
                _roots.scopes[-1].append(local_t2p_l2051_e7ca4a2013_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_173 = local_t2p_l2050_4153e5699b_163
                value_174 = _storage._read_tag_37f69ecb266d05(value_173, _roots.operands[-1])
                value_175 = value_174 != 0
                if value_175:
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l2050_4153e5699b_163
                        value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("get")
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_178, value_179)
                        value_181 = value_180
                        if not value_180:
                            value_182 = local_t2p_l2050_4153e5699b_163
                            value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell("set")
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_184, value_185)
                            value_181 = value_186
                        value_187 = value_181
                        if not value_181:
                            value_188 = local_t2p_l2050_4153e5699b_163
                            value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell("writable")
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_190, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_193)
                            value_195 = not (value_194)
                            value_187 = value_195
                        if value_187:
                            _stmt_stack.append([])
                            try:
                                value_196 = local_t2p_l2043_6d6c4dfcc7_4.get()
                                if value_196:
                                    with _roots.heap.statement_context:
                                        value_197 = _Cell("t2p: strict Proxy receiver descriptor rejection needs its native diagnostic profile")
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_197)
                                        _stmt_stack[-1].append(value_198)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_199 = local_t2p_l2051_e7ca4a2013_171
                        value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("writable")
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(True)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_201, value_202, value_205)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_207 = local_t2p_l2051_e7ca4a2013_171
                        value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(True)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_209, value_210, value_213)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l2051_e7ca4a2013_171
                        value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell("configurable")
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(True)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_217, value_218, value_221)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_223 = local_t2p_l2051_e7ca4a2013_171
                value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("value")
                _stmt_stack[-1].append(value_226)
                value_227 = local_t2p_l2041_07167ea18e_2.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_225, value_226, value_229)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_231 = local_t2p_l2043_6d6c4dfcc7_4.get()
                if value_231:
                    _stmt_stack.append([])
                    try:
                        value_232 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        with _roots.heap.scope_context:
                            try:
                                value_234 = local_t2p_l2042_9a17d679af_3.get()
                                value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                                value_236 = _Cell(value_235)
                                value_237 = local_t2p_l2040_d7a048bb7f_1.get()
                                value_238 = _storage._copy_37f69ecb266d05(value_237, False)
                                value_239 = _Cell(value_238)
                                value_240 = local_t2p_l2051_e7ca4a2013_171
                                value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                                value_242 = _Cell(value_241)
                                value_243 = _Vector([value_236, value_239, value_242], 3)
                                local_t2p_l2052_3fc2f58468_243 = _roots.bind(_Cell(value_243))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_245 = _roots.keep(local_t2p_l2052_3fc2f58468_243)
                            value_246 = value_245
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, value_233, value_247)
                        _stmt_stack[-1].append(value_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_249 = local_t2p_l2042_9a17d679af_3.get()
                _stmt_stack[-1].append(value_249)
                value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = local_t2p_l2040_d7a048bb7f_1.get()
                _stmt_stack[-1].append(value_252)
                value_253 = _storage._copy_37f69ecb266d05(value_252, False)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = local_t2p_l2051_e7ca4a2013_171
                value_256 = _storage._copy_37f69ecb266d05(value_255, False)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0(state, value_251, value_254, value_257)
                return value_258
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c = False
def fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c(state, local_t2p_l2066_d5a66c5a64_0, local_t2p_l2067_d8eca857ac_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c"
    global _linked_fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c = True
    with state._heap.frame(state, (local_t2p_l2066_d5a66c5a64_0, local_t2p_l2067_d8eca857ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2067_d8eca857ac_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2068_5377bab668_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2068_5377bab668_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2068_5377bab668_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.defineProperty called on non-object")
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
                value_13 = local_t2p_l2067_d8eca857ac_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2069_8a3b829e20_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2069_8a3b829e20_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2068_5377bab668_6
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2069_8a3b829e20_18
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2067_d8eca857ac_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_normalizedDescriptor_1608_ff40170993(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0(state, value_22, value_25, value_32)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_34)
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

_linked_fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce = False
def fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce(state, local_t2p_l2161_f4c16a19cc_0, local_t2p_l2162_9f7c4d84a0_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce"
    global _linked_fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_proxyDelete_176095____4eba2483ce = True
    with state._heap.frame(state, (local_t2p_l2161_f4c16a19cc_0, local_t2p_l2162_9f7c4d84a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2161_f4c16a19cc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("deleteProperty")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2162_9f7c4d84a0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_8, value_11, value_12)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06 = False
def fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06"
    global _linked_fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06 = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5 = False
def fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5, unit_51fda80c043a, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184765____9465ba6dd5 = True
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
                value_3 = _Cell("bind")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("bind")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_functionBind_156460____7f7f8a920f), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9 = False
def fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186660____667d6572e9 = True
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
                value_3 = _Cell("endsWith")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187744____43db541b20 = False
def fn_t2p_rt_core_ts_t2p_top_187744____43db541b20(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187744____43db541b20"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187744____43db541b20, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187744____43db541b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187744____43db541b20 = True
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
                value_3 = _Cell("isWellFormed")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIsWellFormed_128235_5ed977d30d), (state, ))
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

_linked_fn_t2p_rt_core_ts_stringIterator_190480____18416b4037 = False
def fn_t2p_rt_core_ts_stringIterator_190480____18416b4037(state, local_t2p_l2215_cc92003ec6_0, local_t2p_l2216_a79b808d12_1):
    "Generated function: fn_t2p_rt_core_ts_stringIterator_190480____18416b4037"
    global _linked_fn_t2p_rt_core_ts_stringIterator_190480____18416b4037, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringIterator_190480____18416b4037:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringIterator_190480____18416b4037 = True
    with state._heap.frame(state, (local_t2p_l2215_cc92003ec6_0, local_t2p_l2216_a79b808d12_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2215_cc92003ec6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("string")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c.get()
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

_linked_fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351 = False
def fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351(state, local_t2p_l2251_949fac3eb5_0, local_t2p_l2252_a76c7c5586_1, local_t2p_l2253_3096a5c0b8_2):
    "Generated function: fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351"
    global _linked_fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351 = True
    with state._heap.frame(state, (local_t2p_l2251_949fac3eb5_0, local_t2p_l2252_a76c7c5586_1, local_t2p_l2253_3096a5c0b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l2251_949fac3eb5_0.get()
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, None)
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2251_949fac3eb5_0.get()
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, None)
                    value_10 = value_9 == 1
                    value_7 = value_10
                local_t2p_l2254_daef655804_10 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2254_daef655804_10
                value_13 = not (value_12)
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2251_949fac3eb5_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell("iterator")
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_16, value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l2255_f5ea7e0899_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l2255_f5ea7e0899_20
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_24)
                            if value_25:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l2251_949fac3eb5_0.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l2255_f5ea7e0899_20
                                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee(state, value_28, value_31)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2253_3096a5c0b8_2.get()
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2252_a76c7c5586_1.get()
                        value_35 = value_34 == ""
                        if value_35:
                            _stmt_stack.append([])
                            try:
                                value_36 = _Cell("t2p: this non-iterable source expression needs its original for-of diagnostic")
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l2252_a76c7c5586_1.get()
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_39)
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
                value_41 = local_t2p_l2254_daef655804_10
                if value_41:
                    value_43 = local_t2p_l2251_949fac3eb5_0.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_45)
                    value_42 = value_46
                else:
                    value_47 = local_t2p_l2251_949fac3eb5_0.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_49)
                    value_42 = value_50
                value_51 = value_42 + " is not iterable"
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_52)
                _stmt_stack[-1].append(value_53)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559 = False
def fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, local_t2p_l2268_b089d2ef09_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559"
    global _linked_fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559 = True
    with state._heap.frame(state, (local_t2p_l2268_b089d2ef09_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2268_b089d2ef09_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2268_b089d2ef09_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l2269_a01c996eda_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2269_a01c996eda_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2269_a01c996eda_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 26
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l2269_a01c996eda_9
                                if value_16.tag != 26:
                                    raise PortableFault(1, None)
                                value_17 = value_16.cells[0].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                                value_20 = not (value_19)
                                value_15 = value_20
                            if value_15:
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = local_t2p_l2269_a01c996eda_9
                                        if value_21.tag != 26:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.cells[0].get()
                                        local_t2p_l2270_5d98dda04f_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l2270_5d98dda04f_22)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_24 = None
                                        try:
                                            value_26 = local_t2p_l2270_5d98dda04f_22
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_25 = value_27
                                        except PortableFault as value_28:
                                            value_24 = value_28
                                            value_25 = None
                                        if value_24 is not None:
                                            raise value_24
                                        value_25._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = local_t2p_l2270_5d98dda04f_22
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell("return")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_33, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l2271_6e7c434a92_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l2271_6e7c434a92_35)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = local_t2p_l2271_6e7c434a92_35
                                        value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                                        value_39 = value_38 == 0
                                        value_40 = value_39
                                        if not value_39:
                                            value_41 = local_t2p_l2271_6e7c434a92_35
                                            value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                                            value_43 = value_42 == 1
                                            value_40 = value_43
                                        if value_40:
                                            def value_44():
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_44()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_45 = local_t2p_l2271_6e7c434a92_35
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l2270_5d98dda04f_22
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        def value_53():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_54 = _Vector([], 0)
                                                    local_t2p_l2272_3a3034b26b_54 = _roots.bind(_Cell(value_54))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_56 = _roots.keep(local_t2p_l2272_3a3034b26b_54)
                                                value_57 = value_56
                                            return value_57
                                        value_58 = _roots.keep(value_53())
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_47, value_52, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        local_t2p_l2273_27c24d3fb4_60 = _roots.bind(_Cell(value_60))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = local_t2p_l2273_27c24d3fb4_60.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _storage._read_tag_37f69ecb266d05(value_62, _roots.operands[-1])
                                        value_64 = value_63 != 6
                                        if value_64:
                                            def value_65():
                                                with _roots.heap.statement_context:
                                                    value_66 = local_t2p_l2273_27c24d3fb4_60.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3(state, value_68)
                                                    value_70 = "Iterator result " + value_69
                                                    value_71 = value_70 + " is not an object"
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_72)
                                                    _stmt_stack[-1].append(value_73)
                                            value_65()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e = False
def fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e(state, local_t2p_l2303_3138060387_0, local_t2p_l2304_d2981250c3_1, local_t2p_l2305_2b7feb29ae_2):
    "Generated function: fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e"
    global _linked_fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e = True
    with state._heap.frame(state, (local_t2p_l2303_3138060387_0, local_t2p_l2304_d2981250c3_1, local_t2p_l2305_2b7feb29ae_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2303_3138060387_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 6
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l2303_3138060387_0.get()
                            if value_7.tag != 6:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                            value_11 = _storage._copy_798546d244897c(value_10, False)
                            local_t2p_l2306_b959f12cc5_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l2306_b959f12cc5_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l2304_d2981250c3_1.get()
                            value_14 = value_13 == "WeakMap"
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l2306_b959f12cc5_11
                                value_18 = _storage._read_tag_798546d244897c(value_16, _stmt_stack[-1])
                                value_19 = value_18 == 19
                                value_15 = value_19
                            if value_15:
                                try:
                                    value_20 = local_t2p_l2306_b959f12cc5_11
                                    if value_20.tag != 19:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.cells[0].get()
                                    _roots.operands[0].append(value_21)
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
                            value_22 = local_t2p_l2304_d2981250c3_1.get()
                            value_23 = value_22 == "WeakSet"
                            value_24 = value_23
                            if value_23:
                                value_25 = local_t2p_l2306_b959f12cc5_11
                                value_27 = _storage._read_tag_798546d244897c(value_25, _stmt_stack[-1])
                                value_28 = value_27 == 20
                                value_24 = value_28
                            if value_24:
                                try:
                                    value_29 = local_t2p_l2306_b959f12cc5_11
                                    if value_29.tag != 20:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.cells[0].get()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l2304_d2981250c3_1.get()
                value_32 = "Method " + value_31
                value_33 = value_32 + ".prototype."
                value_34 = local_t2p_l2305_2b7feb29ae_2.get()
                value_35 = value_33 + value_34
                value_36 = value_35 + " called on incompatible receiver "
                value_37 = local_t2p_l2303_3138060387_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_39)
                value_41 = value_36 + value_40
                value_42 = value_41 + ""
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_43)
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
            _stmt_stack.append([])
            try:
                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122(state)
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

_linked_fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592 = False
def fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592(state, local_t2p_l2410_073e2042a6_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592"
    global _linked_fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesClear_215293____f28a15a592 = True
    with state._heap.frame(state, (local_t2p_l2410_073e2042a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2411_6b69dab564_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l2411_6b69dab564_1
                            value_4 = local_t2p_l2410_073e2042a6_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l2410_073e2042a6_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l2411_6b69dab564_1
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
                                if value_20:
                                    try:
                                        value_21 = None
                                        try:
                                            value_23 = local_t2p_l2410_073e2042a6_0.get()
                                            if value_23 is None:
                                                raise PortableFault(1, None)
                                            value_24 = value_23.get()
                                            value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_22 = value_26
                                        except PortableFault as value_27:
                                            value_21 = value_27
                                            value_22 = None
                                        value_28 = local_t2p_l2411_6b69dab564_1
                                        value_29 = value_28
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_21 is not None:
                                            raise value_21
                                        if value_30 < 0 or value_30 >= len(value_22.cells):
                                            raise PortableFault(1, None)
                                        value_22.cells[value_30].value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_31 = None
                                        try:
                                            value_33 = local_t2p_l2410_073e2042a6_0.get()
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            value_32 = value_36
                                        except PortableFault as value_37:
                                            value_31 = value_37
                                            value_32 = None
                                        value_38 = local_t2p_l2411_6b69dab564_1
                                        value_39 = value_38
                                        if math.isnan(value_39):
                                            value_39 = 0
                                        elif math.isinf(value_39):
                                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                        else:
                                            value_39 = int(value_39)
                                        value_40 = int(value_39) & ((1 << 64) - 1)
                                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        if value_31 is not None:
                                            raise value_31
                                        if value_40 < 0 or value_40 >= len(value_32.cells):
                                            raise PortableFault(1, None)
                                        value_32.cells[value_40].value = _storage._store_37f69ecb266d05(value_32.cells[value_40].value, value_41)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_42 = None
                                        try:
                                            value_44 = local_t2p_l2410_073e2042a6_0.get()
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_43 = value_47
                                        except PortableFault as value_48:
                                            value_42 = value_48
                                            value_43 = None
                                        value_49 = local_t2p_l2411_6b69dab564_1
                                        value_50 = value_49
                                        if math.isnan(value_50):
                                            value_50 = 0
                                        elif math.isinf(value_50):
                                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                        else:
                                            value_50 = int(value_50)
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        if value_42 is not None:
                                            raise value_42
                                        if value_51 < 0 or value_51 >= len(value_43.cells):
                                            raise PortableFault(1, None)
                                        value_43.cells[value_51].value = _storage._store_37f69ecb266d05(value_43.cells[value_51].value, value_52)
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
                                value_53 = local_t2p_l2411_6b69dab564_1
                                value_54 = value_53 + 1.0
                                local_t2p_l2411_6b69dab564_1 = value_54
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
                value_55 = None
                try:
                    value_57 = local_t2p_l2410_073e2042a6_0.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                if value_55 is not None:
                    raise value_55
                value_56._cell(3).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a = False
def fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a(state, local_t2p_l2732_79cec42f0e_0, local_t2p_l2733_78d7a10d67_1):
    "Generated function: fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a"
    global _linked_fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectEntries_252929____d8b1b36f1a = True
    with state._heap.frame(state, (local_t2p_l2732_79cec42f0e_0, local_t2p_l2733_78d7a10d67_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2733_78d7a10d67_1.get()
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
                local_t2p_l2734_635ad4ada6_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2734_635ad4ada6_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2735_c034ba3038_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2736_cb9a03fa13_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l2736_cb9a03fa13_15)
                    value_18 = value_17
                local_t2p_l2737_844783ef6a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2737_844783ef6a_18)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2738_8852c151a6_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l2738_8852c151a6_19
                            value_22 = local_t2p_l2735_c034ba3038_13.get()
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
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l2734_635ad4ada6_8.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2735_c034ba3038_13.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l2738_8852c151a6_19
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
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41(state, value_31, value_38, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l2737_844783ef6a_18
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        def value_43():
                                            nonlocal local_t2p_l2738_8852c151a6_19
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_44 = local_t2p_l2735_c034ba3038_13.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    if value_44 is None:
                                                        raise PortableFault(1, None)
                                                    value_45 = value_44.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l2738_8852c151a6_19
                                                    value_47 = value_46
                                                    if math.isnan(value_47):
                                                        value_47 = 0
                                                    elif math.isinf(value_47):
                                                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                                    else:
                                                        value_47 = int(value_47)
                                                    value_48 = int(value_47) & ((1 << 64) - 1)
                                                    if value_48 < 0 or value_48 >= len(value_45.cells):
                                                        raise PortableFault(1, None)
                                                    value_49 = value_45.cells[value_48].get()
                                                    value_50 = value_49
                                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_50,))
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = local_t2p_l2734_635ad4ada6_8.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = local_t2p_l2735_c034ba3038_13.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l2738_8852c151a6_19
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
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_55, value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _roots.keep(_Vector([value_52, value_64], 2))
                                                    local_t2p_l2739_4a749b00f8_65 = _roots.bind(_Cell(value_65))
                                                value_67 = _roots.keep(local_t2p_l2739_4a749b00f8_65)
                                                value_68 = value_67
                                            return value_68
                                        value_69 = _roots.keep(value_43())
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = value_42.capacity
                                        try:
                                            value_42.cells.append(_Cell(value_71))
                                            value_73 = len(value_42.cells)
                                            value_42.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                                            if value_42.capacity != value_72:
                                                value_42.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_74 = local_t2p_l2738_8852c151a6_19
                                value_75 = value_74 + 1.0
                                local_t2p_l2738_8852c151a6_19 = value_75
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
                value_76 = local_t2p_l2737_844783ef6a_18
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_77)
                _stmt_stack[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf = False
def fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, local_t2p_l2763_b1d3a21de2_0, local_t2p_l2764_72bd61a0ff_1, local_t2p_l2765_0ccec465b3_2, local_t2p_l2766_626e1d221d_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf"
    global _linked_fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf = True
    with state._heap.frame(state, (local_t2p_l2763_b1d3a21de2_0, local_t2p_l2764_72bd61a0ff_1, local_t2p_l2765_0ccec465b3_2, local_t2p_l2766_626e1d221d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2763_b1d3a21de2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2764_72bd61a0ff_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_requirePropertyBase_25600_b6c08c22cf(state, value_7, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2763_b1d3a21de2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2764_72bd61a0ff_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2765_0ccec465b3_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2766_626e1d221d_3.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_15, value_20, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6 = False
def fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6(state, local_t2p_l2840_81ff64ef66_0, local_t2p_l2841_db0f8ef34d_1):
    "Generated function: fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6"
    global _linked_fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsRemainder_264731____bd656962c6 = True
    with state._heap.frame(state, (local_t2p_l2840_81ff64ef66_0, local_t2p_l2841_db0f8ef34d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2840_81ff64ef66_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_5)
                value_7 = local_t2p_l2841_db0f8ef34d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_9)
                if value_10 == 0.0:
                    value_11 = float('nan')
                else:
                    try:
                        value_11 = math.fmod(value_6, value_10)
                    except ValueError:
                        value_11 = float('nan')
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84 = False
def fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84(state, local_t2p_l2924_edf74d251e_0, local_t2p_l2925_dc1e7ef6a5_1):
    "Generated function: fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84"
    global _linked_fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathCeil_272521____25f49c6f84 = True
    with state._heap.frame(state, (local_t2p_l2924_edf74d251e_0, local_t2p_l2925_dc1e7ef6a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2925_dc1e7ef6a5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04 = False
def fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04(state, local_t2p_l2992_3109e5909f_0, local_t2p_l2993_e5cea47005_1):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04"
    global _linked_fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04 = True
    with state._heap.frame(state, (local_t2p_l2992_3109e5909f_0, local_t2p_l2993_e5cea47005_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2993_e5cea47005_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_7)
                local_t2p_l2994_cd3209d387_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2994_cd3209d387_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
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

_linked_fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c = False
def fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c(state, local_t2p_l3059_e17b1495a5_0, local_t2p_l3060_d7dffe13b2_1, local_t2p_l3061_cc8022d6d4_2, local_t2p_l3062_fcd4418959_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c"
    global _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c = True
    with state._heap.frame(state, (local_t2p_l3059_e17b1495a5_0, local_t2p_l3060_d7dffe13b2_1, local_t2p_l3061_cc8022d6d4_2, local_t2p_l3062_fcd4418959_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3060_d7dffe13b2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3063_448bf3ad9f_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3064_873c5c774d_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l3064_873c5c774d_9
                            value_12 = local_t2p_l3063_448bf3ad9f_8.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            try:
                                local_t2p_l3065_4cc9e4b2f3_18 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l3066_e09aba16e3_19 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_21 = local_t2p_l3066_e09aba16e3_19
                                            value_22 = local_t2p_l3061_cc8022d6d4_2.get()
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
                                            def value_29():
                                                nonlocal local_t2p_l3064_873c5c774d_9, local_t2p_l3065_4cc9e4b2f3_18, local_t2p_l3066_e09aba16e3_19
                                                with _roots.heap.statement_context:
                                                    value_30 = local_t2p_l3061_cc8022d6d4_2.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = local_t2p_l3066_e09aba16e3_19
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
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = _Cell(value_36)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = local_t2p_l3063_448bf3ad9f_8.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    if value_38 is None:
                                                        raise PortableFault(1, None)
                                                    value_39 = value_38.get()
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = local_t2p_l3064_873c5c774d_9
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
                                                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_37, value_45)
                                                    if value_46:
                                                        try:
                                                            local_t2p_l3065_4cc9e4b2f3_18 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_29()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_47():
                                                nonlocal local_t2p_l3064_873c5c774d_9, local_t2p_l3065_4cc9e4b2f3_18, local_t2p_l3066_e09aba16e3_19
                                                try:
                                                    value_48 = local_t2p_l3066_e09aba16e3_19
                                                    value_49 = value_48 + 1.0
                                                    local_t2p_l3066_e09aba16e3_19 = value_49
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_47()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_50 = local_t2p_l3065_4cc9e4b2f3_18
                                value_51 = not (value_50)
                                value_52 = value_51
                                if value_51:
                                    value_53 = local_t2p_l3060_d7dffe13b2_1.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l3063_448bf3ad9f_8.get()
                                    _stmt_stack[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l3064_873c5c774d_9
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
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(True)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, value_55, value_63, value_64)
                                    value_52 = value_65
                                if value_52:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_66 = local_t2p_l3060_d7dffe13b2_1.get()
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = local_t2p_l3063_448bf3ad9f_8.get()
                                            _stmt_stack[-1].append(value_69)
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l3064_873c5c774d_9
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
                                            value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_68, value_76)
                                            _stmt_stack[-1].append(value_77)
                                            local_t2p_l3067_6697fd0620_77 = _roots.bind(_Cell(value_77))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_79 = local_t2p_l3062_fcd4418959_3.get()
                                            if value_79:
                                                def value_80():
                                                    nonlocal local_t2p_l3064_873c5c774d_9, local_t2p_l3065_4cc9e4b2f3_18
                                                    with _roots.heap.statement_context:
                                                        value_81 = local_t2p_l3059_e17b1495a5_0.get()
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = local_t2p_l3063_448bf3ad9f_8.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = local_t2p_l3064_873c5c774d_9
                                                        value_87 = value_86
                                                        if math.isnan(value_87):
                                                            value_87 = 0
                                                        elif math.isinf(value_87):
                                                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                                        else:
                                                            value_87 = int(value_87)
                                                        value_88 = int(value_87) & ((1 << 64) - 1)
                                                        if value_88 < 0 or value_88 >= len(value_85.cells):
                                                            raise PortableFault(1, None)
                                                        value_89 = value_85.cells[value_88].get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = local_t2p_l3067_6697fd0620_77.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_83, value_91, value_94)
                                                value_80()
                                            else:
                                                def value_96():
                                                    nonlocal local_t2p_l3064_873c5c774d_9, local_t2p_l3065_4cc9e4b2f3_18
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l3059_e17b1495a5_0.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l3063_448bf3ad9f_8.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = local_t2p_l3064_873c5c774d_9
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
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = local_t2p_l3067_6697fd0620_77.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(True)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_99, value_107, value_110, value_111)
                                                value_96()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_113 = local_t2p_l3064_873c5c774d_9
                                value_114 = value_113 + 1.0
                                local_t2p_l3064_873c5c774d_9 = value_114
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

_linked_fn_t2p_rt_core_ts_t2p_top_292550____023650769e = False
def fn_t2p_rt_core_ts_t2p_top_292550____023650769e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292550____023650769e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292550____023650769e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292550____023650769e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_292550____023650769e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d = False
def fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberToString_276927____0cc6560054(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberToString_276927____0cc6560054, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberToString_276927____0cc6560054), (state, ))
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

_linked_fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623 = False
def fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623(state):
    "Generated function: fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623"
    global _linked_fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3 = False
def fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3"
    global _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_9)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc = False
def fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d = False
def fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228 = False
def fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_186187____e9bcb103ea(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9 = False
def fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9(state)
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

_linked_fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf = False
def fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf(state):
    "Generated function: fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf"
    global _linked_fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242(state)
                    def clone():
                        return value_1()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c = False
def fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c"
    global _linked_fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242(state)
                    def clone():
                        return value_1()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93f7035f6f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93f7035f6f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_activeErrorFactory_1987___4dd2f6e623(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayGlobalCache_12335____2c20159165(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionConstructorCache__fab3e61794(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_185067_done___ini_e0f262888d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakSetClassCache_202713__51ef1df9f1(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_07d73273df(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_07d73273df"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_realmExit_289004___initia_463a2a54bf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296(state)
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
