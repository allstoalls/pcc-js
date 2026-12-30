# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, local_t2p_l14068_dddc2a6cbf_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14068_dddc2a6cbf_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l14068_dddc2a6cbf_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14068_dddc2a6cbf_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60 = False
def fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, local_t2p_l14370_c126c95f49_0, local_t2p_l14371_8996171a82_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60"
    global _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60 = True
    with state._heap.frame(state, (local_t2p_l14370_c126c95f49_0, local_t2p_l14371_8996171a82_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14370_c126c95f49_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l14371_8996171a82_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9 = False
def fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, local_t2p_l14394_902c056e86_0, local_t2p_l14395_341874df92_1, local_t2p_l14396_9aaf8e213b_2, local_t2p_l14397_e71187b662_3, local_t2p_l14398_1bd604ddda_4, local_t2p_l14399_76e413b2f7_5, local_t2p_l14400_c5e8ba43da_6) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9"
    global _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9, unit_851cbb19034b, unit_881de94e997a, unit_ba81cffc06f1, unit_db2dacd70e19, unit_e6652cdee45c, unit_ea7d341df42a, unit_efc399a19347, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9 = True
    with state._heap.frame(state, (local_t2p_l14394_902c056e86_0, local_t2p_l14395_341874df92_1, local_t2p_l14396_9aaf8e213b_2, local_t2p_l14397_e71187b662_3, local_t2p_l14398_1bd604ddda_4, local_t2p_l14399_76e413b2f7_5, local_t2p_l14400_c5e8ba43da_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l14394_902c056e86_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l14401_4f118a98ac_10 = _roots.bind(_Cell(value_10))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l14395_341874df92_1.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l14402_15d2facd47_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l14394_902c056e86_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                local_t2p_l14403_5283843297_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = local_t2p_l14396_9aaf8e213b_2.get()
                local_t2p_l14404_5ea9018c5e_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = local_t2p_l14397_e71187b662_3.get()
                local_t2p_l14405_81629d957c_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l14401_4f118a98ac_10.get()
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                value_29 = local_t2p_l14404_5ea9018c5e_22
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
                                local_t2p_l14406_53aa94e71e_32 = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l14400_c5e8ba43da_6.get()
                                value_35 = value_34 > 0.0
                                if value_35:
                                    value_37 = local_t2p_l14405_81629d957c_24
                                    value_36 = value_37
                                else:
                                    value_38 = local_t2p_l14395_341874df92_1.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l14405_81629d957c_24
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l14403_5283843297_20
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_efc399a19347.fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5(state, value_39, value_41, value_43)
                                    value_36 = value_44
                                local_t2p_l14407_754972a211_44 = value_36
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l14408_c03f63b158_45 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l14406_53aa94e71e_32
                                value_48 = value_47 == 0.0
                                if value_48:
                                    try:
                                        value_49 = local_t2p_l14405_81629d957c_24
                                        return value_49
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l14406_53aa94e71e_32
                                        value_51 = value_50 == 1.0
                                        if value_51:
                                            def value_52():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                with _roots.heap.statement_context:
                                                    value_53 = local_t2p_l14407_754972a211_44
                                                    value_54 = value_53 >= 0.0
                                                    value_55 = value_54
                                                    if value_54:
                                                        value_56 = local_t2p_l14407_754972a211_44
                                                        value_57 = local_t2p_l14402_15d2facd47_16
                                                        value_58 = value_56 < value_57
                                                        value_55 = value_58
                                                    value_59 = value_55
                                                    if value_55:
                                                        value_60 = local_t2p_l14395_341874df92_1.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = local_t2p_l14407_754972a211_44
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l14403_5283843297_20
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_61, value_63, value_65)
                                                        value_67 = local_t2p_l14401_4f118a98ac_10.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l14404_5ea9018c5e_22
                                                        value_70 = value_69 + 1.0
                                                        value_71 = value_70
                                                        if math.isnan(value_71):
                                                            value_71 = 0
                                                        elif math.isinf(value_71):
                                                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                                        else:
                                                            value_71 = int(value_71)
                                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                                        if value_72 < 0 or value_72 >= len(value_68.cells):
                                                            raise PortableFault(1, None)
                                                        value_73 = value_68.cells[value_72].get()
                                                        value_74 = value_66 == value_73
                                                        value_59 = value_74
                                                    if value_59:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l14400_c5e8ba43da_6.get()
                                                            value_76 = value_75 > 0.0
                                                            if value_76:
                                                                value_78 = local_t2p_l14405_81629d957c_24
                                                                value_79 = local_t2p_l14395_341874df92_1.get()
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = local_t2p_l14407_754972a211_44
                                                                value_82 = _Cell(value_81)
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = local_t2p_l14403_5283843297_20
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_80, value_82, value_84)
                                                                value_86 = value_78 + value_85
                                                                value_77 = value_86
                                                            else:
                                                                value_87 = local_t2p_l14407_754972a211_44
                                                                value_77 = value_87
                                                            local_t2p_l14405_81629d957c_24 = value_77
                                                        try:
                                                            value_88 = local_t2p_l14404_5ea9018c5e_22
                                                            value_89 = value_88 + 2.0
                                                            local_t2p_l14404_5ea9018c5e_22 = value_89
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        try:
                                                            local_t2p_l14408_c03f63b158_45 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                            value_52()
                                        else:
                                            def value_90():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                with _roots.heap.statement_context:
                                                    value_91 = local_t2p_l14406_53aa94e71e_32
                                                    value_92 = value_91 == 2.0
                                                    if value_92:
                                                        with _roots.heap.statement_context:
                                                            value_93 = local_t2p_l14407_754972a211_44
                                                            value_94 = value_93 >= 0.0
                                                            value_95 = value_94
                                                            if value_94:
                                                                value_96 = local_t2p_l14407_754972a211_44
                                                                value_97 = local_t2p_l14402_15d2facd47_16
                                                                value_98 = value_96 < value_97
                                                                value_95 = value_98
                                                            value_99 = value_95
                                                            if value_95:
                                                                value_100 = local_t2p_l14401_4f118a98ac_10.get()
                                                                _stmt_stack[-1].append(value_100)
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = local_t2p_l14404_5ea9018c5e_22
                                                                value_103 = value_102 + 1.0
                                                                value_104 = value_103
                                                                if math.isnan(value_104):
                                                                    value_104 = 0
                                                                elif math.isinf(value_104):
                                                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                                                else:
                                                                    value_104 = int(value_104)
                                                                value_105 = int(value_104) & ((1 << 64) - 1)
                                                                if value_105 < 0 or value_105 >= len(value_101.cells):
                                                                    raise PortableFault(1, None)
                                                                value_106 = value_101.cells[value_105].get()
                                                                value_107 = value_106 == 1.0
                                                                value_108 = value_107
                                                                if not value_107:
                                                                    value_109 = local_t2p_l14395_341874df92_1.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = _Cell(value_109)
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = local_t2p_l14407_754972a211_44
                                                                    value_112 = _Cell(value_111)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = local_t2p_l14403_5283843297_20
                                                                    value_114 = _Cell(value_113)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_110, value_112, value_114)
                                                                    value_116 = _Cell(value_115)
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_116)
                                                                    value_118 = not (value_117)
                                                                    value_108 = value_118
                                                                value_99 = value_108
                                                            if value_99:
                                                                with _roots.heap.statement_context:
                                                                    value_119 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                    value_120 = value_119 > 0.0
                                                                    if value_120:
                                                                        value_122 = local_t2p_l14405_81629d957c_24
                                                                        value_123 = local_t2p_l14395_341874df92_1.get()
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = _Cell(value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = local_t2p_l14407_754972a211_44
                                                                        value_126 = _Cell(value_125)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = local_t2p_l14403_5283843297_20
                                                                        value_128 = _Cell(value_127)
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_124, value_126, value_128)
                                                                        value_130 = value_122 + value_129
                                                                        value_121 = value_130
                                                                    else:
                                                                        value_131 = local_t2p_l14407_754972a211_44
                                                                        value_121 = value_131
                                                                    local_t2p_l14405_81629d957c_24 = value_121
                                                                try:
                                                                    value_132 = local_t2p_l14404_5ea9018c5e_22
                                                                    value_133 = value_132 + 2.0
                                                                    local_t2p_l14404_5ea9018c5e_22 = value_133
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                try:
                                                                    local_t2p_l14408_c03f63b158_45 = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_134 = local_t2p_l14406_53aa94e71e_32
                                                            value_135 = value_134 == 3.0
                                                            value_136 = value_135
                                                            if not value_135:
                                                                value_137 = local_t2p_l14406_53aa94e71e_32
                                                                value_138 = value_137 == 17.0
                                                                value_136 = value_138
                                                            if value_136:
                                                                with _roots.heap.statement_context:
                                                                    value_139 = local_t2p_l14407_754972a211_44
                                                                    value_140 = value_139 < 0.0
                                                                    value_141 = value_140
                                                                    if not value_140:
                                                                        value_142 = local_t2p_l14407_754972a211_44
                                                                        value_143 = local_t2p_l14402_15d2facd47_16
                                                                        value_144 = value_142 >= value_143
                                                                        value_141 = value_144
                                                                    if value_141:
                                                                        try:
                                                                            local_t2p_l14408_c03f63b158_45 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_145 = local_t2p_l14395_341874df92_1.get()
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _Cell(value_145)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = local_t2p_l14407_754972a211_44
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = local_t2p_l14403_5283843297_20
                                                                            value_150 = _Cell(value_149)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_146, value_148, value_150)
                                                                            local_t2p_l14409_3c2a6829af_151 = value_151
                                                                        with _roots.heap.statement_context:
                                                                            value_153 = local_t2p_l14401_4f118a98ac_10.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = _Cell(value_153)
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_156 = _Cell(value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = local_t2p_l14401_4f118a98ac_10.get()
                                                                            _stmt_stack[-1].append(value_157)
                                                                            if value_157 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_158 = value_157.get()
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_160 = value_159 + 1.0
                                                                            value_161 = value_160
                                                                            if math.isnan(value_161):
                                                                                value_161 = 0
                                                                            elif math.isinf(value_161):
                                                                                value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                                                            else:
                                                                                value_161 = int(value_161)
                                                                            value_162 = int(value_161) & ((1 << 64) - 1)
                                                                            if value_162 < 0 or value_162 >= len(value_158.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_163 = value_158.cells[value_162].get()
                                                                            value_164 = _Cell(value_163)
                                                                            _stmt_stack[-1].append(value_164)
                                                                            value_165 = local_t2p_l14409_3c2a6829af_151
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, value_154, value_156, value_164, value_166)
                                                                            local_t2p_l14410_9b20c6fe73_167 = value_167
                                                                        with _roots.heap.statement_context:
                                                                            value_169 = local_t2p_l14410_9b20c6fe73_167
                                                                            value_170 = not (value_169)
                                                                            value_171 = value_170
                                                                            if value_170:
                                                                                value_172 = local_t2p_l14406_53aa94e71e_32
                                                                                value_173 = value_172 == 17.0
                                                                                value_171 = value_173
                                                                            if value_171:
                                                                                with _roots.heap.statement_context:
                                                                                    value_174 = local_t2p_l14409_3c2a6829af_151
                                                                                    value_175 = _Cell(value_174)
                                                                                    _stmt_stack[-1].append(value_175)
                                                                                    value_176 = local_t2p_l14403_5283843297_20
                                                                                    value_177 = _Cell(value_176)
                                                                                    _stmt_stack[-1].append(value_177)
                                                                                    value_178 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_178)
                                                                                    value_179 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_175, value_177, value_178)
                                                                                    local_t2p_l14411_4509dcbeaa_179 = value_179
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_181 = local_t2p_l14411_4509dcbeaa_179
                                                                                            value_182 = local_t2p_l14409_3c2a6829af_151
                                                                                            value_183 = value_181 != value_182
                                                                                            value_184 = value_183
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_184:
                                                                                            break
                                                                                        try:
                                                                                            def value_185():
                                                                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14409_3c2a6829af_151, local_t2p_l14410_9b20c6fe73_167, local_t2p_l14411_4509dcbeaa_179
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_186 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                    _stmt_stack[-1].append(value_186)
                                                                                                    value_187 = _Cell(value_186)
                                                                                                    _stmt_stack[-1].append(value_187)
                                                                                                    value_188 = local_t2p_l14404_5ea9018c5e_22
                                                                                                    value_189 = _Cell(value_188)
                                                                                                    _stmt_stack[-1].append(value_189)
                                                                                                    value_190 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                    _stmt_stack[-1].append(value_190)
                                                                                                    if value_190 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_191 = value_190.get()
                                                                                                    _stmt_stack[-1].append(value_191)
                                                                                                    value_192 = local_t2p_l14404_5ea9018c5e_22
                                                                                                    value_193 = value_192 + 1.0
                                                                                                    value_194 = value_193
                                                                                                    if math.isnan(value_194):
                                                                                                        value_194 = 0
                                                                                                    elif math.isinf(value_194):
                                                                                                        value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                                                                                                    else:
                                                                                                        value_194 = int(value_194)
                                                                                                    value_195 = int(value_194) & ((1 << 64) - 1)
                                                                                                    if value_195 < 0 or value_195 >= len(value_191.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_196 = value_191.cells[value_195].get()
                                                                                                    value_197 = _Cell(value_196)
                                                                                                    _stmt_stack[-1].append(value_197)
                                                                                                    value_198 = local_t2p_l14411_4509dcbeaa_179
                                                                                                    value_199 = _Cell(value_198)
                                                                                                    _stmt_stack[-1].append(value_199)
                                                                                                    value_200 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, value_187, value_189, value_197, value_199)
                                                                                                    if value_200:
                                                                                                        try:
                                                                                                            local_t2p_l14410_9b20c6fe73_167 = True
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
                                                                                                    value_201 = local_t2p_l14411_4509dcbeaa_179
                                                                                                    value_202 = _Cell(value_201)
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    value_203 = local_t2p_l14403_5283843297_20
                                                                                                    value_204 = _Cell(value_203)
                                                                                                    _stmt_stack[-1].append(value_204)
                                                                                                    value_205 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_205)
                                                                                                    value_206 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_202, value_204, value_205)
                                                                                                    local_t2p_l14411_4509dcbeaa_179 = value_206
                                                                                            value_185()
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
                                                                        with _roots.heap.statement_context:
                                                                            value_207 = local_t2p_l14410_9b20c6fe73_167
                                                                            value_208 = local_t2p_l14401_4f118a98ac_10.get()
                                                                            _stmt_stack[-1].append(value_208)
                                                                            if value_208 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_209 = value_208.get()
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_211 = value_210 + 2.0
                                                                            value_212 = value_211
                                                                            if math.isnan(value_212):
                                                                                value_212 = 0
                                                                            elif math.isinf(value_212):
                                                                                value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                                                            else:
                                                                                value_212 = int(value_212)
                                                                            value_213 = int(value_212) & ((1 << 64) - 1)
                                                                            if value_213 < 0 or value_213 >= len(value_209.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_214 = value_209.cells[value_213].get()
                                                                            value_215 = value_214 == 1.0
                                                                            value_216 = value_207 != value_215
                                                                            if value_216:
                                                                                with _roots.heap.statement_context:
                                                                                    value_217 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                                    value_218 = value_217 > 0.0
                                                                                    if value_218:
                                                                                        value_220 = local_t2p_l14405_81629d957c_24
                                                                                        value_221 = local_t2p_l14395_341874df92_1.get()
                                                                                        _stmt_stack[-1].append(value_221)
                                                                                        value_222 = _Cell(value_221)
                                                                                        _stmt_stack[-1].append(value_222)
                                                                                        value_223 = local_t2p_l14407_754972a211_44
                                                                                        value_224 = _Cell(value_223)
                                                                                        _stmt_stack[-1].append(value_224)
                                                                                        value_225 = local_t2p_l14403_5283843297_20
                                                                                        value_226 = _Cell(value_225)
                                                                                        _stmt_stack[-1].append(value_226)
                                                                                        value_227 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_222, value_224, value_226)
                                                                                        value_228 = value_220 + value_227
                                                                                        value_219 = value_228
                                                                                    else:
                                                                                        value_229 = local_t2p_l14407_754972a211_44
                                                                                        value_219 = value_229
                                                                                    local_t2p_l14405_81629d957c_24 = value_219
                                                                                try:
                                                                                    value_230 = local_t2p_l14404_5ea9018c5e_22
                                                                                    value_231 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                    if value_231 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_232 = value_231.get()
                                                                                    value_233 = local_t2p_l14404_5ea9018c5e_22
                                                                                    value_234 = value_233 + 1.0
                                                                                    value_235 = value_234
                                                                                    if math.isnan(value_235):
                                                                                        value_235 = 0
                                                                                    elif math.isinf(value_235):
                                                                                        value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                                                                                    else:
                                                                                        value_235 = int(value_235)
                                                                                    value_236 = int(value_235) & ((1 << 64) - 1)
                                                                                    if value_236 < 0 or value_236 >= len(value_232.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_237 = value_232.cells[value_236].get()
                                                                                    value_238 = 2.0 * value_237
                                                                                    value_239 = 3.0 + value_238
                                                                                    value_240 = value_230 + value_239
                                                                                    local_t2p_l14404_5ea9018c5e_22 = value_240
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                try:
                                                                                    local_t2p_l14408_c03f63b158_45 = False
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_241 = local_t2p_l14406_53aa94e71e_32
                                                                    value_242 = value_241 == 4.0
                                                                    if value_242:
                                                                        with _roots.heap.statement_context:
                                                                            value_243 = local_t2p_l14398_1bd604ddda_4.get()
                                                                            _stmt_stack[-1].append(value_243)
                                                                            if value_243 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_244 = value_243.get()
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_245 = (value_244._fields[2].get() if value_244._addressed & (1 << 2) else value_244._fields[2])
                                                                            _stmt_stack[-1].append(value_245)
                                                                            if value_245 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_246 = value_245.get()
                                                                            _stmt_stack[-1].append(value_246)
                                                                            value_247 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_248 = local_t2p_l14401_4f118a98ac_10.get()
                                                                            _stmt_stack[-1].append(value_248)
                                                                            if value_248 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_249 = value_248.get()
                                                                            _stmt_stack[-1].append(value_249)
                                                                            value_250 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_251 = value_250 + 2.0
                                                                            value_252 = value_251
                                                                            if math.isnan(value_252):
                                                                                value_252 = 0
                                                                            elif math.isinf(value_252):
                                                                                value_252 = ((1 << 64) - 1) if value_252 > 0 else 0
                                                                            else:
                                                                                value_252 = int(value_252)
                                                                            value_253 = int(value_252) & ((1 << 64) - 1)
                                                                            if value_253 < 0 or value_253 >= len(value_249.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_254 = value_249.cells[value_253].get()
                                                                            value_255 = value_247 + value_254
                                                                            value_256 = value_246.capacity
                                                                            try:
                                                                                value_246.cells.append(_Cell(value_255))
                                                                                value_257 = len(value_246.cells)
                                                                                value_246.capacity = value_256 if value_257 <= value_256 else max(value_257, max(1, value_256 * 2))
                                                                                if value_246.capacity != value_256:
                                                                                    value_246.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            value_258 = local_t2p_l14398_1bd604ddda_4.get()
                                                                            _stmt_stack[-1].append(value_258)
                                                                            if value_258 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_259 = value_258.get()
                                                                            _stmt_stack[-1].append(value_259)
                                                                            value_260 = (value_259._fields[2].get() if value_259._addressed & (1 << 2) else value_259._fields[2])
                                                                            _stmt_stack[-1].append(value_260)
                                                                            if value_260 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_261 = value_260.get()
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = local_t2p_l14405_81629d957c_24
                                                                            value_263 = value_261.capacity
                                                                            try:
                                                                                value_261.cells.append(_Cell(value_262))
                                                                                value_264 = len(value_261.cells)
                                                                                value_261.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                                                                if value_261.capacity != value_263:
                                                                                    value_261.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            value_265 = local_t2p_l14398_1bd604ddda_4.get()
                                                                            _stmt_stack[-1].append(value_265)
                                                                            if value_265 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_266 = value_265.get()
                                                                            _stmt_stack[-1].append(value_266)
                                                                            value_267 = (value_266._fields[2].get() if value_266._addressed & (1 << 2) else value_266._fields[2])
                                                                            _stmt_stack[-1].append(value_267)
                                                                            if value_267 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_268 = value_267.get()
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = local_t2p_l14398_1bd604ddda_4.get()
                                                                            _stmt_stack[-1].append(value_269)
                                                                            if value_269 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_270 = value_269.get()
                                                                            _stmt_stack[-1].append(value_270)
                                                                            value_271 = (value_270._fields[3].get() if value_270._addressed & (1 << 3) else value_270._fields[3])
                                                                            _stmt_stack[-1].append(value_271)
                                                                            if value_271 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_272 = value_271.get()
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = len(value_272.cells)
                                                                            value_274 = int(value_273) & ((1 << 64) - 1)
                                                                            value_275 = float(value_274)
                                                                            value_276 = value_268.capacity
                                                                            try:
                                                                                value_268.cells.append(_Cell(value_275))
                                                                                value_277 = len(value_268.cells)
                                                                                value_268.capacity = value_276 if value_277 <= value_276 else max(value_277, max(1, value_276 * 2))
                                                                                if value_268.capacity != value_276:
                                                                                    value_268.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        try:
                                                                            value_278 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_279 = local_t2p_l14401_4f118a98ac_10.get()
                                                                            if value_279 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_280 = value_279.get()
                                                                            value_281 = local_t2p_l14404_5ea9018c5e_22
                                                                            value_282 = value_281 + 1.0
                                                                            value_283 = value_282
                                                                            if math.isnan(value_283):
                                                                                value_283 = 0
                                                                            elif math.isinf(value_283):
                                                                                value_283 = ((1 << 64) - 1) if value_283 > 0 else 0
                                                                            else:
                                                                                value_283 = int(value_283)
                                                                            value_284 = int(value_283) & ((1 << 64) - 1)
                                                                            if value_284 < 0 or value_284 >= len(value_280.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_285 = value_280.cells[value_284].get()
                                                                            value_286 = value_278 + value_285
                                                                            local_t2p_l14404_5ea9018c5e_22 = value_286
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_287 = local_t2p_l14406_53aa94e71e_32
                                                                            value_288 = value_287 == 5.0
                                                                            if value_288:
                                                                                try:
                                                                                    value_289 = local_t2p_l14404_5ea9018c5e_22
                                                                                    value_290 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                    if value_290 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_291 = value_290.get()
                                                                                    value_292 = local_t2p_l14404_5ea9018c5e_22
                                                                                    value_293 = value_292 + 1.0
                                                                                    value_294 = value_293
                                                                                    if math.isnan(value_294):
                                                                                        value_294 = 0
                                                                                    elif math.isinf(value_294):
                                                                                        value_294 = ((1 << 64) - 1) if value_294 > 0 else 0
                                                                                    else:
                                                                                        value_294 = int(value_294)
                                                                                    value_295 = int(value_294) & ((1 << 64) - 1)
                                                                                    if value_295 < 0 or value_295 >= len(value_291.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_296 = value_291.cells[value_295].get()
                                                                                    value_297 = value_289 + value_296
                                                                                    local_t2p_l14404_5ea9018c5e_22 = value_297
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_298 = local_t2p_l14406_53aa94e71e_32
                                                                                    value_299 = value_298 == 6.0
                                                                                    if value_299:
                                                                                        def value_300():
                                                                                            nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                            with _roots.heap.statement_context:
                                                                                                value_301 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                _stmt_stack[-1].append(value_301)
                                                                                                value_302 = _Cell(value_301)
                                                                                                _stmt_stack[-1].append(value_302)
                                                                                                value_303 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                _stmt_stack[-1].append(value_303)
                                                                                                if value_303 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_304 = value_303.get()
                                                                                                _stmt_stack[-1].append(value_304)
                                                                                                value_305 = local_t2p_l14404_5ea9018c5e_22
                                                                                                value_306 = value_305 + 1.0
                                                                                                value_307 = value_306
                                                                                                if math.isnan(value_307):
                                                                                                    value_307 = 0
                                                                                                elif math.isinf(value_307):
                                                                                                    value_307 = ((1 << 64) - 1) if value_307 > 0 else 0
                                                                                                else:
                                                                                                    value_307 = int(value_307)
                                                                                                value_308 = int(value_307) & ((1 << 64) - 1)
                                                                                                if value_308 < 0 or value_308 >= len(value_304.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_309 = value_304.cells[value_308].get()
                                                                                                value_310 = _Cell(value_309)
                                                                                                _stmt_stack[-1].append(value_310)
                                                                                                value_311 = local_t2p_l14405_81629d957c_24
                                                                                                value_312 = _Cell(value_311)
                                                                                                _stmt_stack[-1].append(value_312)
                                                                                                value_313 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_302, value_310, value_312)
                                                                                            try:
                                                                                                value_314 = local_t2p_l14404_5ea9018c5e_22
                                                                                                value_315 = value_314 + 2.0
                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_315
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_300()
                                                                                    else:
                                                                                        def value_316():
                                                                                            nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                            with _roots.heap.statement_context:
                                                                                                value_317 = local_t2p_l14406_53aa94e71e_32
                                                                                                value_318 = value_317 == 7.0
                                                                                                if value_318:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_319 = local_t2p_l14405_81629d957c_24
                                                                                                        value_320 = value_319 == 0.0
                                                                                                        value_321 = value_320
                                                                                                        if not value_320:
                                                                                                            value_322 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                            _stmt_stack[-1].append(value_322)
                                                                                                            if value_322 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_323 = value_322.get()
                                                                                                            _stmt_stack[-1].append(value_323)
                                                                                                            value_324 = local_t2p_l14404_5ea9018c5e_22
                                                                                                            value_325 = value_324 + 1.0
                                                                                                            value_326 = value_325
                                                                                                            if math.isnan(value_326):
                                                                                                                value_326 = 0
                                                                                                            elif math.isinf(value_326):
                                                                                                                value_326 = ((1 << 64) - 1) if value_326 > 0 else 0
                                                                                                            else:
                                                                                                                value_326 = int(value_326)
                                                                                                            value_327 = int(value_326) & ((1 << 64) - 1)
                                                                                                            if value_327 < 0 or value_327 >= len(value_323.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_328 = value_323.cells[value_327].get()
                                                                                                            value_329 = value_328 == 1.0
                                                                                                            value_330 = value_329
                                                                                                            if value_329:
                                                                                                                value_331 = local_t2p_l14395_341874df92_1.get()
                                                                                                                _stmt_stack[-1].append(value_331)
                                                                                                                if value_331 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_332 = value_331.get()
                                                                                                                _stmt_stack[-1].append(value_332)
                                                                                                                value_333 = local_t2p_l14405_81629d957c_24
                                                                                                                value_334 = value_333 - 1.0
                                                                                                                value_335 = value_334
                                                                                                                if math.isnan(value_335):
                                                                                                                    value_335 = 0
                                                                                                                elif math.isinf(value_335):
                                                                                                                    value_335 = ((1 << 64) - 1) if value_335 > 0 else 0
                                                                                                                else:
                                                                                                                    value_335 = int(value_335)
                                                                                                                value_336 = int(value_335) & ((1 << 64) - 1)
                                                                                                                if value_336 < 0 or value_336 >= len(value_332.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_337 = value_332.cells[value_336].get()
                                                                                                                value_338 = _Cell(value_337)
                                                                                                                _stmt_stack[-1].append(value_338)
                                                                                                                value_339 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_338)
                                                                                                                value_330 = value_339
                                                                                                            value_321 = value_330
                                                                                                        if value_321:
                                                                                                            try:
                                                                                                                value_340 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                value_341 = value_340 + 2.0
                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_341
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                        else:
                                                                                                            try:
                                                                                                                local_t2p_l14408_c03f63b158_45 = False
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_342 = local_t2p_l14406_53aa94e71e_32
                                                                                                        value_343 = value_342 == 8.0
                                                                                                        if value_343:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_344 = local_t2p_l14405_81629d957c_24
                                                                                                                value_345 = local_t2p_l14402_15d2facd47_16
                                                                                                                value_346 = value_344 >= value_345
                                                                                                                value_347 = value_346
                                                                                                                if not value_346:
                                                                                                                    value_348 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                    _stmt_stack[-1].append(value_348)
                                                                                                                    if value_348 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_349 = value_348.get()
                                                                                                                    _stmt_stack[-1].append(value_349)
                                                                                                                    value_350 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                    value_351 = value_350 + 1.0
                                                                                                                    value_352 = value_351
                                                                                                                    if math.isnan(value_352):
                                                                                                                        value_352 = 0
                                                                                                                    elif math.isinf(value_352):
                                                                                                                        value_352 = ((1 << 64) - 1) if value_352 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_352 = int(value_352)
                                                                                                                    value_353 = int(value_352) & ((1 << 64) - 1)
                                                                                                                    if value_353 < 0 or value_353 >= len(value_349.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_354 = value_349.cells[value_353].get()
                                                                                                                    value_355 = value_354 == 1.0
                                                                                                                    value_356 = value_355
                                                                                                                    if value_355:
                                                                                                                        value_357 = local_t2p_l14395_341874df92_1.get()
                                                                                                                        _stmt_stack[-1].append(value_357)
                                                                                                                        if value_357 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_358 = value_357.get()
                                                                                                                        _stmt_stack[-1].append(value_358)
                                                                                                                        value_359 = local_t2p_l14405_81629d957c_24
                                                                                                                        value_360 = value_359
                                                                                                                        if math.isnan(value_360):
                                                                                                                            value_360 = 0
                                                                                                                        elif math.isinf(value_360):
                                                                                                                            value_360 = ((1 << 64) - 1) if value_360 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_360 = int(value_360)
                                                                                                                        value_361 = int(value_360) & ((1 << 64) - 1)
                                                                                                                        if value_361 < 0 or value_361 >= len(value_358.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_362 = value_358.cells[value_361].get()
                                                                                                                        value_363 = _Cell(value_362)
                                                                                                                        _stmt_stack[-1].append(value_363)
                                                                                                                        value_364 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_363)
                                                                                                                        value_356 = value_364
                                                                                                                    value_347 = value_356
                                                                                                                if value_347:
                                                                                                                    try:
                                                                                                                        value_365 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                        value_366 = value_365 + 2.0
                                                                                                                        local_t2p_l14404_5ea9018c5e_22 = value_366
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    try:
                                                                                                                        local_t2p_l14408_c03f63b158_45 = False
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                        else:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_367 = local_t2p_l14406_53aa94e71e_32
                                                                                                                value_368 = value_367 == 9.0
                                                                                                                if value_368:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_369 = local_t2p_l14405_81629d957c_24
                                                                                                                        value_370 = value_369 > 0.0
                                                                                                                        value_371 = value_370
                                                                                                                        if value_370:
                                                                                                                            value_372 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                            _stmt_stack[-1].append(value_372)
                                                                                                                            if value_372 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_373 = value_372.get()
                                                                                                                            _stmt_stack[-1].append(value_373)
                                                                                                                            value_374 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                            value_375 = value_374 + 2.0
                                                                                                                            value_376 = value_375
                                                                                                                            if math.isnan(value_376):
                                                                                                                                value_376 = 0
                                                                                                                            elif math.isinf(value_376):
                                                                                                                                value_376 = ((1 << 64) - 1) if value_376 > 0 else 0
                                                                                                                            else:
                                                                                                                                value_376 = int(value_376)
                                                                                                                            value_377 = int(value_376) & ((1 << 64) - 1)
                                                                                                                            if value_377 < 0 or value_377 >= len(value_373.cells):
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_378 = value_373.cells[value_377].get()
                                                                                                                            value_379 = value_378 == 1.0
                                                                                                                            if value_379:
                                                                                                                                value_381 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                _stmt_stack[-1].append(value_381)
                                                                                                                                if value_381 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_382 = value_381.get()
                                                                                                                                _stmt_stack[-1].append(value_382)
                                                                                                                                value_383 = local_t2p_l14405_81629d957c_24
                                                                                                                                value_384 = value_383 - 1.0
                                                                                                                                value_385 = value_384
                                                                                                                                if math.isnan(value_385):
                                                                                                                                    value_385 = 0
                                                                                                                                elif math.isinf(value_385):
                                                                                                                                    value_385 = ((1 << 64) - 1) if value_385 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_385 = int(value_385)
                                                                                                                                value_386 = int(value_385) & ((1 << 64) - 1)
                                                                                                                                if value_386 < 0 or value_386 >= len(value_382.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_387 = value_382.cells[value_386].get()
                                                                                                                                value_388 = _Cell(value_387)
                                                                                                                                _stmt_stack[-1].append(value_388)
                                                                                                                                value_389 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_389)
                                                                                                                                value_390 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_388, value_389)
                                                                                                                                value_380 = value_390
                                                                                                                            else:
                                                                                                                                value_391 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                _stmt_stack[-1].append(value_391)
                                                                                                                                if value_391 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_392 = value_391.get()
                                                                                                                                _stmt_stack[-1].append(value_392)
                                                                                                                                value_393 = local_t2p_l14405_81629d957c_24
                                                                                                                                value_394 = value_393 - 1.0
                                                                                                                                value_395 = value_394
                                                                                                                                if math.isnan(value_395):
                                                                                                                                    value_395 = 0
                                                                                                                                elif math.isinf(value_395):
                                                                                                                                    value_395 = ((1 << 64) - 1) if value_395 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_395 = int(value_395)
                                                                                                                                value_396 = int(value_395) & ((1 << 64) - 1)
                                                                                                                                if value_396 < 0 or value_396 >= len(value_392.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_397 = value_392.cells[value_396].get()
                                                                                                                                value_380 = value_397
                                                                                                                            value_398 = _Cell(value_380)
                                                                                                                            _stmt_stack[-1].append(value_398)
                                                                                                                            value_399 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, value_398)
                                                                                                                            value_371 = value_399
                                                                                                                        local_t2p_l14412_b76349a04f_399 = value_371
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_401 = local_t2p_l14405_81629d957c_24
                                                                                                                        value_402 = local_t2p_l14402_15d2facd47_16
                                                                                                                        value_403 = value_401 < value_402
                                                                                                                        value_404 = value_403
                                                                                                                        if value_403:
                                                                                                                            value_405 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                            _stmt_stack[-1].append(value_405)
                                                                                                                            if value_405 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_406 = value_405.get()
                                                                                                                            _stmt_stack[-1].append(value_406)
                                                                                                                            value_407 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                            value_408 = value_407 + 2.0
                                                                                                                            value_409 = value_408
                                                                                                                            if math.isnan(value_409):
                                                                                                                                value_409 = 0
                                                                                                                            elif math.isinf(value_409):
                                                                                                                                value_409 = ((1 << 64) - 1) if value_409 > 0 else 0
                                                                                                                            else:
                                                                                                                                value_409 = int(value_409)
                                                                                                                            value_410 = int(value_409) & ((1 << 64) - 1)
                                                                                                                            if value_410 < 0 or value_410 >= len(value_406.cells):
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_411 = value_406.cells[value_410].get()
                                                                                                                            value_412 = value_411 == 1.0
                                                                                                                            if value_412:
                                                                                                                                value_414 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                _stmt_stack[-1].append(value_414)
                                                                                                                                if value_414 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_415 = value_414.get()
                                                                                                                                _stmt_stack[-1].append(value_415)
                                                                                                                                value_416 = local_t2p_l14405_81629d957c_24
                                                                                                                                value_417 = value_416
                                                                                                                                if math.isnan(value_417):
                                                                                                                                    value_417 = 0
                                                                                                                                elif math.isinf(value_417):
                                                                                                                                    value_417 = ((1 << 64) - 1) if value_417 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_417 = int(value_417)
                                                                                                                                value_418 = int(value_417) & ((1 << 64) - 1)
                                                                                                                                if value_418 < 0 or value_418 >= len(value_415.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_419 = value_415.cells[value_418].get()
                                                                                                                                value_420 = _Cell(value_419)
                                                                                                                                _stmt_stack[-1].append(value_420)
                                                                                                                                value_421 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_421)
                                                                                                                                value_422 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_420, value_421)
                                                                                                                                value_413 = value_422
                                                                                                                            else:
                                                                                                                                value_423 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                _stmt_stack[-1].append(value_423)
                                                                                                                                if value_423 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_424 = value_423.get()
                                                                                                                                _stmt_stack[-1].append(value_424)
                                                                                                                                value_425 = local_t2p_l14405_81629d957c_24
                                                                                                                                value_426 = value_425
                                                                                                                                if math.isnan(value_426):
                                                                                                                                    value_426 = 0
                                                                                                                                elif math.isinf(value_426):
                                                                                                                                    value_426 = ((1 << 64) - 1) if value_426 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_426 = int(value_426)
                                                                                                                                value_427 = int(value_426) & ((1 << 64) - 1)
                                                                                                                                if value_427 < 0 or value_427 >= len(value_424.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_428 = value_424.cells[value_427].get()
                                                                                                                                value_413 = value_428
                                                                                                                            value_429 = _Cell(value_413)
                                                                                                                            _stmt_stack[-1].append(value_429)
                                                                                                                            value_430 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, value_429)
                                                                                                                            value_404 = value_430
                                                                                                                        local_t2p_l14413_5b55c20f91_430 = value_404
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_432 = local_t2p_l14412_b76349a04f_399
                                                                                                                        value_433 = local_t2p_l14413_5b55c20f91_430
                                                                                                                        value_434 = value_432 != value_433
                                                                                                                        value_435 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                        _stmt_stack[-1].append(value_435)
                                                                                                                        if value_435 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_436 = value_435.get()
                                                                                                                        _stmt_stack[-1].append(value_436)
                                                                                                                        value_437 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                        value_438 = value_437 + 1.0
                                                                                                                        value_439 = value_438
                                                                                                                        if math.isnan(value_439):
                                                                                                                            value_439 = 0
                                                                                                                        elif math.isinf(value_439):
                                                                                                                            value_439 = ((1 << 64) - 1) if value_439 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_439 = int(value_439)
                                                                                                                        value_440 = int(value_439) & ((1 << 64) - 1)
                                                                                                                        if value_440 < 0 or value_440 >= len(value_436.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_441 = value_436.cells[value_440].get()
                                                                                                                        value_442 = value_441 == 1.0
                                                                                                                        value_443 = value_434 != value_442
                                                                                                                        if value_443:
                                                                                                                            try:
                                                                                                                                value_444 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                value_445 = value_444 + 3.0
                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_445
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                        else:
                                                                                                                            try:
                                                                                                                                local_t2p_l14408_c03f63b158_45 = False
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_446 = local_t2p_l14406_53aa94e71e_32
                                                                                                                        value_447 = value_446 == 10.0
                                                                                                                        value_448 = value_447
                                                                                                                        if not value_447:
                                                                                                                            value_449 = local_t2p_l14406_53aa94e71e_32
                                                                                                                            value_450 = value_449 == 18.0
                                                                                                                            value_448 = value_450
                                                                                                                        if value_448:
                                                                                                                            try:
                                                                                                                                value_451 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                if value_451 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_452 = value_451.get()
                                                                                                                                value_453 = (value_452._fields[0].get() if value_452._addressed & (1 << 0) else value_452._fields[0])
                                                                                                                                if value_453 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_454 = value_453.get()
                                                                                                                                value_455 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                if value_455 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_456 = value_455.get()
                                                                                                                                value_457 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                value_458 = value_457 + 1.0
                                                                                                                                value_459 = value_458
                                                                                                                                if math.isnan(value_459):
                                                                                                                                    value_459 = 0
                                                                                                                                elif math.isinf(value_459):
                                                                                                                                    value_459 = ((1 << 64) - 1) if value_459 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_459 = int(value_459)
                                                                                                                                value_460 = int(value_459) & ((1 << 64) - 1)
                                                                                                                                if value_460 < 0 or value_460 >= len(value_456.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_461 = value_456.cells[value_460].get()
                                                                                                                                value_462 = value_461 * 2.0
                                                                                                                                value_463 = value_462
                                                                                                                                if math.isnan(value_463):
                                                                                                                                    value_463 = 0
                                                                                                                                elif math.isinf(value_463):
                                                                                                                                    value_463 = ((1 << 64) - 1) if value_463 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_463 = int(value_463)
                                                                                                                                value_464 = int(value_463) & ((1 << 64) - 1)
                                                                                                                                if value_464 < 0 or value_464 >= len(value_454.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_465 = value_454.cells[value_464].get()
                                                                                                                                local_t2p_l14414_1793d9e465_465 = value_465
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            try:
                                                                                                                                value_467 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                if value_467 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_468 = value_467.get()
                                                                                                                                value_469 = (value_468._fields[0].get() if value_468._addressed & (1 << 0) else value_468._fields[0])
                                                                                                                                if value_469 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_470 = value_469.get()
                                                                                                                                value_471 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                if value_471 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_472 = value_471.get()
                                                                                                                                value_473 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                value_474 = value_473 + 1.0
                                                                                                                                value_475 = value_474
                                                                                                                                if math.isnan(value_475):
                                                                                                                                    value_475 = 0
                                                                                                                                elif math.isinf(value_475):
                                                                                                                                    value_475 = ((1 << 64) - 1) if value_475 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_475 = int(value_475)
                                                                                                                                value_476 = int(value_475) & ((1 << 64) - 1)
                                                                                                                                if value_476 < 0 or value_476 >= len(value_472.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_477 = value_472.cells[value_476].get()
                                                                                                                                value_478 = value_477 * 2.0
                                                                                                                                value_479 = value_478 + 1.0
                                                                                                                                value_480 = value_479
                                                                                                                                if math.isnan(value_480):
                                                                                                                                    value_480 = 0
                                                                                                                                elif math.isinf(value_480):
                                                                                                                                    value_480 = ((1 << 64) - 1) if value_480 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_480 = int(value_480)
                                                                                                                                value_481 = int(value_480) & ((1 << 64) - 1)
                                                                                                                                if value_481 < 0 or value_481 >= len(value_470.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_482 = value_470.cells[value_481].get()
                                                                                                                                local_t2p_l14415_32fb70c050_482 = value_482
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_484 = local_t2p_l14414_1793d9e465_465
                                                                                                                                value_485 = value_484 < 0.0
                                                                                                                                value_486 = value_485
                                                                                                                                if not value_485:
                                                                                                                                    value_487 = local_t2p_l14415_32fb70c050_482
                                                                                                                                    value_488 = value_487 < 0.0
                                                                                                                                    value_486 = value_488
                                                                                                                                if value_486:
                                                                                                                                    def value_489():
                                                                                                                                        nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14414_1793d9e465_465, local_t2p_l14415_32fb70c050_482
                                                                                                                                        try:
                                                                                                                                            value_490 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                            value_491 = value_490 + 2.0
                                                                                                                                            local_t2p_l14404_5ea9018c5e_22 = value_491
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                    value_489()
                                                                                                                                else:
                                                                                                                                    def value_492():
                                                                                                                                        nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14414_1793d9e465_465, local_t2p_l14415_32fb70c050_482
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_493 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                                                                                            value_494 = value_493 > 0.0
                                                                                                                                            if value_494:
                                                                                                                                                value_496 = local_t2p_l14405_81629d957c_24
                                                                                                                                                value_497 = local_t2p_l14415_32fb70c050_482
                                                                                                                                                value_498 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                value_499 = value_497 - value_498
                                                                                                                                                value_500 = value_496 + value_499
                                                                                                                                                value_495 = value_500
                                                                                                                                            else:
                                                                                                                                                value_501 = local_t2p_l14405_81629d957c_24
                                                                                                                                                value_495 = value_501
                                                                                                                                            value_502 = local_t2p_l14402_15d2facd47_16
                                                                                                                                            value_503 = value_495 > value_502
                                                                                                                                            value_504 = value_503
                                                                                                                                            if not value_503:
                                                                                                                                                value_505 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                                                                                                value_506 = value_505 < 0.0
                                                                                                                                                value_507 = value_506
                                                                                                                                                if value_506:
                                                                                                                                                    value_508 = local_t2p_l14405_81629d957c_24
                                                                                                                                                    value_509 = local_t2p_l14415_32fb70c050_482
                                                                                                                                                    value_510 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                    value_511 = value_509 - value_510
                                                                                                                                                    value_512 = value_508 - value_511
                                                                                                                                                    value_513 = value_512 < 0.0
                                                                                                                                                    value_507 = value_513
                                                                                                                                                value_504 = value_507
                                                                                                                                            if value_504:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                            else:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l14416_8f616e8441_513 = True
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    value_515 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                                                                                                    value_516 = value_515 > 0.0
                                                                                                                                                    if value_516:
                                                                                                                                                        value_518 = local_t2p_l14405_81629d957c_24
                                                                                                                                                        value_517 = value_518
                                                                                                                                                    else:
                                                                                                                                                        value_519 = local_t2p_l14405_81629d957c_24
                                                                                                                                                        value_520 = local_t2p_l14415_32fb70c050_482
                                                                                                                                                        value_521 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                        value_522 = value_520 - value_521
                                                                                                                                                        value_523 = value_519 - value_522
                                                                                                                                                        value_517 = value_523
                                                                                                                                                    local_t2p_l14417_f61a830b67_523 = value_517
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l14418_b0ac8aac12_524 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_526 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                            value_527 = local_t2p_l14415_32fb70c050_482
                                                                                                                                                            value_528 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                            value_529 = value_527 - value_528
                                                                                                                                                            value_530 = value_526 < value_529
                                                                                                                                                            value_531 = value_530
                                                                                                                                                            if value_530:
                                                                                                                                                                value_532 = local_t2p_l14416_8f616e8441_513
                                                                                                                                                                value_531 = value_532
                                                                                                                                                            value_533 = value_531
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_533:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_534 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                value_535 = value_534 == 18.0
                                                                                                                                                                value_536 = value_535
                                                                                                                                                                if value_535:
                                                                                                                                                                    value_537 = local_t2p_l14403_5283843297_20
                                                                                                                                                                    value_536 = value_537
                                                                                                                                                                if value_536:
                                                                                                                                                                    value_539 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_539)
                                                                                                                                                                    value_540 = _Cell(value_539)
                                                                                                                                                                    _stmt_stack[-1].append(value_540)
                                                                                                                                                                    value_541 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                                    value_542 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                    value_543 = value_541 + value_542
                                                                                                                                                                    value_544 = _Cell(value_543)
                                                                                                                                                                    _stmt_stack[-1].append(value_544)
                                                                                                                                                                    value_545 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_545)
                                                                                                                                                                    value_546 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_540, value_544, value_545)
                                                                                                                                                                    value_538 = value_546
                                                                                                                                                                else:
                                                                                                                                                                    value_547 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_547)
                                                                                                                                                                    if value_547 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_548 = value_547.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_548)
                                                                                                                                                                    value_549 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                                    value_550 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                    value_551 = value_549 + value_550
                                                                                                                                                                    value_552 = value_551
                                                                                                                                                                    if math.isnan(value_552):
                                                                                                                                                                        value_552 = 0
                                                                                                                                                                    elif math.isinf(value_552):
                                                                                                                                                                        value_552 = ((1 << 64) - 1) if value_552 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_552 = int(value_552)
                                                                                                                                                                    value_553 = int(value_552) & ((1 << 64) - 1)
                                                                                                                                                                    if value_553 < 0 or value_553 >= len(value_548.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_554 = value_548.cells[value_553].get()
                                                                                                                                                                    value_538 = value_554
                                                                                                                                                                local_t2p_l14419_083b9bb2dd_554 = value_538
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_556 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                value_557 = value_556 == 18.0
                                                                                                                                                                value_558 = value_557
                                                                                                                                                                if value_557:
                                                                                                                                                                    value_559 = local_t2p_l14403_5283843297_20
                                                                                                                                                                    value_558 = value_559
                                                                                                                                                                if value_558:
                                                                                                                                                                    value_561 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_561)
                                                                                                                                                                    value_562 = _Cell(value_561)
                                                                                                                                                                    _stmt_stack[-1].append(value_562)
                                                                                                                                                                    value_563 = local_t2p_l14417_f61a830b67_523
                                                                                                                                                                    value_564 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                    value_565 = value_563 + value_564
                                                                                                                                                                    value_566 = _Cell(value_565)
                                                                                                                                                                    _stmt_stack[-1].append(value_566)
                                                                                                                                                                    value_567 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_567)
                                                                                                                                                                    value_568 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_562, value_566, value_567)
                                                                                                                                                                    value_560 = value_568
                                                                                                                                                                else:
                                                                                                                                                                    value_569 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_569)
                                                                                                                                                                    if value_569 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_570 = value_569.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_570)
                                                                                                                                                                    value_571 = local_t2p_l14417_f61a830b67_523
                                                                                                                                                                    value_572 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                    value_573 = value_571 + value_572
                                                                                                                                                                    value_574 = value_573
                                                                                                                                                                    if math.isnan(value_574):
                                                                                                                                                                        value_574 = 0
                                                                                                                                                                    elif math.isinf(value_574):
                                                                                                                                                                        value_574 = ((1 << 64) - 1) if value_574 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_574 = int(value_574)
                                                                                                                                                                    value_575 = int(value_574) & ((1 << 64) - 1)
                                                                                                                                                                    if value_575 < 0 or value_575 >= len(value_570.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_576 = value_570.cells[value_575].get()
                                                                                                                                                                    value_560 = value_576
                                                                                                                                                                local_t2p_l14420_13c969e79a_576 = value_560
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_578 = local_t2p_l14419_083b9bb2dd_554
                                                                                                                                                                value_579 = local_t2p_l14420_13c969e79a_576
                                                                                                                                                                value_580 = value_578 != value_579
                                                                                                                                                                value_581 = value_580
                                                                                                                                                                if value_580:
                                                                                                                                                                    value_582 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                    value_583 = value_582 == 10.0
                                                                                                                                                                    value_584 = value_583
                                                                                                                                                                    if not value_583:
                                                                                                                                                                        value_585 = local_t2p_l14419_083b9bb2dd_554
                                                                                                                                                                        value_586 = _Cell(value_585)
                                                                                                                                                                        _stmt_stack[-1].append(value_586)
                                                                                                                                                                        value_587 = local_t2p_l14403_5283843297_20
                                                                                                                                                                        value_588 = _Cell(value_587)
                                                                                                                                                                        _stmt_stack[-1].append(value_588)
                                                                                                                                                                        value_589 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_586, value_588)
                                                                                                                                                                        value_590 = local_t2p_l14420_13c969e79a_576
                                                                                                                                                                        value_591 = _Cell(value_590)
                                                                                                                                                                        _stmt_stack[-1].append(value_591)
                                                                                                                                                                        value_592 = local_t2p_l14403_5283843297_20
                                                                                                                                                                        value_593 = _Cell(value_592)
                                                                                                                                                                        _stmt_stack[-1].append(value_593)
                                                                                                                                                                        value_594 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_591, value_593)
                                                                                                                                                                        value_595 = value_589 != value_594
                                                                                                                                                                        value_584 = value_595
                                                                                                                                                                    value_581 = value_584
                                                                                                                                                                if value_581:
                                                                                                                                                                    try:
                                                                                                                                                                        local_t2p_l14416_8f616e8441_513 = False
                                                                                                                                                                    finally:
                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                else:
                                                                                                                                                                    pass
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_596 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                value_597 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                value_598 = value_597 == 18.0
                                                                                                                                                                value_599 = value_598
                                                                                                                                                                if value_598:
                                                                                                                                                                    value_600 = local_t2p_l14403_5283843297_20
                                                                                                                                                                    value_599 = value_600
                                                                                                                                                                if value_599:
                                                                                                                                                                    value_602 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_602)
                                                                                                                                                                    value_603 = _Cell(value_602)
                                                                                                                                                                    _stmt_stack[-1].append(value_603)
                                                                                                                                                                    value_604 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                                    value_605 = local_t2p_l14418_b0ac8aac12_524
                                                                                                                                                                    value_606 = value_604 + value_605
                                                                                                                                                                    value_607 = _Cell(value_606)
                                                                                                                                                                    _stmt_stack[-1].append(value_607)
                                                                                                                                                                    value_608 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_608)
                                                                                                                                                                    value_609 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_603, value_607, value_608)
                                                                                                                                                                    value_601 = value_609
                                                                                                                                                                else:
                                                                                                                                                                    value_601 = 1.0
                                                                                                                                                                value_610 = value_596 + value_601
                                                                                                                                                                local_t2p_l14418_b0ac8aac12_524 = value_610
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
                                                                                                                                                    value_611 = local_t2p_l14416_8f616e8441_513
                                                                                                                                                    if value_611:
                                                                                                                                                        try:
                                                                                                                                                            value_612 = local_t2p_l14405_81629d957c_24
                                                                                                                                                            value_613 = local_t2p_l14400_c5e8ba43da_6.get()
                                                                                                                                                            value_614 = local_t2p_l14415_32fb70c050_482
                                                                                                                                                            value_615 = local_t2p_l14414_1793d9e465_465
                                                                                                                                                            value_616 = value_614 - value_615
                                                                                                                                                            value_617 = value_613 * value_616
                                                                                                                                                            value_618 = value_612 + value_617
                                                                                                                                                            local_t2p_l14405_81629d957c_24 = value_618
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        try:
                                                                                                                                                            value_619 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                            value_620 = value_619 + 2.0
                                                                                                                                                            local_t2p_l14404_5ea9018c5e_22 = value_620
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                    else:
                                                                                                                                                        try:
                                                                                                                                                            local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                    value_492()
                                                                                                                        else:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_621 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                value_622 = value_621 == 11.0
                                                                                                                                value_623 = value_622
                                                                                                                                if not value_622:
                                                                                                                                    value_624 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                    value_625 = value_624 == 15.0
                                                                                                                                    value_623 = value_625
                                                                                                                                if value_623:
                                                                                                                                    def value_626():
                                                                                                                                        nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_627 = _Vector([], 0)
                                                                                                                                                                local_t2p_l14421_e28f1b1c30_627 = _roots.bind(_Cell(value_627))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_629 = _roots.keep(local_t2p_l14421_e28f1b1c30_627)
                                                                                                                                                            value_630 = value_629
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_631 = _Vector([], 0)
                                                                                                                                                                local_t2p_l14422_2555815710_631 = _roots.bind(_Cell(value_631))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_633 = _roots.keep(local_t2p_l14422_2555815710_631)
                                                                                                                                                            value_634 = value_633
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_635 = _Vector([], 0)
                                                                                                                                                                local_t2p_l14423_19d760d0c5_635 = _roots.bind(_Cell(value_635))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_637 = _roots.keep(local_t2p_l14423_19d760d0c5_635)
                                                                                                                                                            value_638 = value_637
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_639 = _Vector([], 0)
                                                                                                                                                                local_t2p_l14424_8d23eb889c_639 = _roots.bind(_Cell(value_639))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_641 = _roots.keep(local_t2p_l14424_8d23eb889c_639)
                                                                                                                                                            value_642 = value_641
                                                                                                                                                        value_643 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(value_630, value_634, value_638, value_642))
                                                                                                                                                        local_t2p_l14425_edcfcdc61d_643 = _roots.bind(_Cell(value_643))
                                                                                                                                                    value_645 = _roots.keep(local_t2p_l14425_edcfcdc61d_643)
                                                                                                                                                    value_646 = value_645
                                                                                                                                                local_t2p_l14426_0942107fca_646 = _roots.bind(_Cell(value_646))
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l14427_adf5bb9fc0_647 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_649 = local_t2p_l14427_adf5bb9fc0_647
                                                                                                                                                            value_650 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                            if value_650 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_651 = value_650.get()
                                                                                                                                                            value_652 = (value_651._fields[0].get() if value_651._addressed & (1 << 0) else value_651._fields[0])
                                                                                                                                                            if value_652 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_653 = value_652.get()
                                                                                                                                                            value_654 = len(value_653.cells)
                                                                                                                                                            value_655 = int(value_654) & ((1 << 64) - 1)
                                                                                                                                                            value_656 = float(value_655)
                                                                                                                                                            value_657 = value_649 < value_656
                                                                                                                                                            value_658 = value_657
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_658:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_659 = local_t2p_l14426_0942107fca_646.get()
                                                                                                                                                                _stmt_stack[-1].append(value_659)
                                                                                                                                                                if value_659 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_660 = value_659.get()
                                                                                                                                                                _stmt_stack[-1].append(value_660)
                                                                                                                                                                value_661 = (value_660._fields[0].get() if value_660._addressed & (1 << 0) else value_660._fields[0])
                                                                                                                                                                _stmt_stack[-1].append(value_661)
                                                                                                                                                                if value_661 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_662 = value_661.get()
                                                                                                                                                                _stmt_stack[-1].append(value_662)
                                                                                                                                                                value_663 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                _stmt_stack[-1].append(value_663)
                                                                                                                                                                if value_663 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_664 = value_663.get()
                                                                                                                                                                _stmt_stack[-1].append(value_664)
                                                                                                                                                                value_665 = (value_664._fields[0].get() if value_664._addressed & (1 << 0) else value_664._fields[0])
                                                                                                                                                                _stmt_stack[-1].append(value_665)
                                                                                                                                                                if value_665 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_666 = value_665.get()
                                                                                                                                                                _stmt_stack[-1].append(value_666)
                                                                                                                                                                value_667 = local_t2p_l14427_adf5bb9fc0_647
                                                                                                                                                                value_668 = value_667
                                                                                                                                                                if math.isnan(value_668):
                                                                                                                                                                    value_668 = 0
                                                                                                                                                                elif math.isinf(value_668):
                                                                                                                                                                    value_668 = ((1 << 64) - 1) if value_668 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_668 = int(value_668)
                                                                                                                                                                value_669 = int(value_668) & ((1 << 64) - 1)
                                                                                                                                                                if value_669 < 0 or value_669 >= len(value_666.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_670 = value_666.cells[value_669].get()
                                                                                                                                                                value_671 = value_662.capacity
                                                                                                                                                                try:
                                                                                                                                                                    value_662.cells.append(_Cell(value_670))
                                                                                                                                                                    value_672 = len(value_662.cells)
                                                                                                                                                                    value_662.capacity = value_671 if value_672 <= value_671 else max(value_672, max(1, value_671 * 2))
                                                                                                                                                                    if value_662.capacity != value_671:
                                                                                                                                                                        value_662.owner = object()
                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                        except _Continue:
                                                                                                                                                            pass
                                                                                                                                                        except _Break:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            try:
                                                                                                                                                                value_673 = local_t2p_l14427_adf5bb9fc0_647
                                                                                                                                                                value_674 = value_673 + 1.0
                                                                                                                                                                local_t2p_l14427_adf5bb9fc0_647 = value_674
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
                                                                                                                                                    local_t2p_l14428_a2c08bb396_674 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_676 = local_t2p_l14428_a2c08bb396_674
                                                                                                                                                            value_677 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                            if value_677 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_678 = value_677.get()
                                                                                                                                                            value_679 = (value_678._fields[1].get() if value_678._addressed & (1 << 1) else value_678._fields[1])
                                                                                                                                                            if value_679 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_680 = value_679.get()
                                                                                                                                                            value_681 = len(value_680.cells)
                                                                                                                                                            value_682 = int(value_681) & ((1 << 64) - 1)
                                                                                                                                                            value_683 = float(value_682)
                                                                                                                                                            value_684 = value_676 < value_683
                                                                                                                                                            value_685 = value_684
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_685:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_686 = local_t2p_l14426_0942107fca_646.get()
                                                                                                                                                                _stmt_stack[-1].append(value_686)
                                                                                                                                                                if value_686 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_687 = value_686.get()
                                                                                                                                                                _stmt_stack[-1].append(value_687)
                                                                                                                                                                value_688 = (value_687._fields[1].get() if value_687._addressed & (1 << 1) else value_687._fields[1])
                                                                                                                                                                _stmt_stack[-1].append(value_688)
                                                                                                                                                                if value_688 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_689 = value_688.get()
                                                                                                                                                                _stmt_stack[-1].append(value_689)
                                                                                                                                                                value_690 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                _stmt_stack[-1].append(value_690)
                                                                                                                                                                if value_690 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_691 = value_690.get()
                                                                                                                                                                _stmt_stack[-1].append(value_691)
                                                                                                                                                                value_692 = (value_691._fields[1].get() if value_691._addressed & (1 << 1) else value_691._fields[1])
                                                                                                                                                                _stmt_stack[-1].append(value_692)
                                                                                                                                                                if value_692 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_693 = value_692.get()
                                                                                                                                                                _stmt_stack[-1].append(value_693)
                                                                                                                                                                value_694 = local_t2p_l14428_a2c08bb396_674
                                                                                                                                                                value_695 = value_694
                                                                                                                                                                if math.isnan(value_695):
                                                                                                                                                                    value_695 = 0
                                                                                                                                                                elif math.isinf(value_695):
                                                                                                                                                                    value_695 = ((1 << 64) - 1) if value_695 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_695 = int(value_695)
                                                                                                                                                                value_696 = int(value_695) & ((1 << 64) - 1)
                                                                                                                                                                if value_696 < 0 or value_696 >= len(value_693.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_697 = value_693.cells[value_696].get()
                                                                                                                                                                value_698 = value_689.capacity
                                                                                                                                                                try:
                                                                                                                                                                    value_689.cells.append(_Cell(value_697))
                                                                                                                                                                    value_699 = len(value_689.cells)
                                                                                                                                                                    value_689.capacity = value_698 if value_699 <= value_698 else max(value_699, max(1, value_698 * 2))
                                                                                                                                                                    if value_689.capacity != value_698:
                                                                                                                                                                        value_689.owner = object()
                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                        except _Continue:
                                                                                                                                                            pass
                                                                                                                                                        except _Break:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            try:
                                                                                                                                                                value_700 = local_t2p_l14428_a2c08bb396_674
                                                                                                                                                                value_701 = value_700 + 1.0
                                                                                                                                                                local_t2p_l14428_a2c08bb396_674 = value_701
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
                                                                                                                                                local_t2p_l14429_1f2de884e2_701 = False
                                                                                                                                            finally:
                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                value_703 = local_t2p_l14394_902c056e86_0.get()
                                                                                                                                                _stmt_stack[-1].append(value_703)
                                                                                                                                                value_704 = _Cell(value_703)
                                                                                                                                                _stmt_stack[-1].append(value_704)
                                                                                                                                                value_705 = local_t2p_l14395_341874df92_1.get()
                                                                                                                                                _stmt_stack[-1].append(value_705)
                                                                                                                                                value_706 = _Cell(value_705)
                                                                                                                                                _stmt_stack[-1].append(value_706)
                                                                                                                                                value_707 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                value_708 = value_707 + 3.0
                                                                                                                                                value_709 = _Cell(value_708)
                                                                                                                                                _stmt_stack[-1].append(value_709)
                                                                                                                                                value_710 = local_t2p_l14405_81629d957c_24
                                                                                                                                                value_711 = _Cell(value_710)
                                                                                                                                                _stmt_stack[-1].append(value_711)
                                                                                                                                                value_712 = local_t2p_l14426_0942107fca_646.get()
                                                                                                                                                _stmt_stack[-1].append(value_712)
                                                                                                                                                value_713 = _Cell(value_712)
                                                                                                                                                _stmt_stack[-1].append(value_713)
                                                                                                                                                value_714 = -(1.0)
                                                                                                                                                value_715 = _Cell(value_714)
                                                                                                                                                _stmt_stack[-1].append(value_715)
                                                                                                                                                value_716 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                value_717 = value_716 == 11.0
                                                                                                                                                if value_717:
                                                                                                                                                    value_718 = 1.0
                                                                                                                                                else:
                                                                                                                                                    value_719 = -(1.0)
                                                                                                                                                    value_718 = value_719
                                                                                                                                                value_720 = _Cell(value_718)
                                                                                                                                                _stmt_stack[-1].append(value_720)
                                                                                                                                                value_721 = fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, value_704, value_706, value_709, value_711, value_713, value_715, value_720)
                                                                                                                                                value_722 = value_721 >= 0.0
                                                                                                                                                local_t2p_l14429_1f2de884e2_701 = value_722
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                value_723 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                _stmt_stack[-1].append(value_723)
                                                                                                                                                if value_723 is None:
                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                value_724 = value_723.get()
                                                                                                                                                _stmt_stack[-1].append(value_724)
                                                                                                                                                value_725 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                value_726 = value_725 + 1.0
                                                                                                                                                value_727 = value_726
                                                                                                                                                if math.isnan(value_727):
                                                                                                                                                    value_727 = 0
                                                                                                                                                elif math.isinf(value_727):
                                                                                                                                                    value_727 = ((1 << 64) - 1) if value_727 > 0 else 0
                                                                                                                                                else:
                                                                                                                                                    value_727 = int(value_727)
                                                                                                                                                value_728 = int(value_727) & ((1 << 64) - 1)
                                                                                                                                                if value_728 < 0 or value_728 >= len(value_724.cells):
                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                value_729 = value_724.cells[value_728].get()
                                                                                                                                                value_730 = value_729 == 1.0
                                                                                                                                                if value_730:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_731 = local_t2p_l14429_1f2de884e2_701
                                                                                                                                                        if value_731:
                                                                                                                                                            try:
                                                                                                                                                                local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                        else:
                                                                                                                                                            try:
                                                                                                                                                                value_732 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                value_733 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                if value_733 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_734 = value_733.get()
                                                                                                                                                                value_735 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                value_736 = value_735 + 2.0
                                                                                                                                                                value_737 = value_736
                                                                                                                                                                if math.isnan(value_737):
                                                                                                                                                                    value_737 = 0
                                                                                                                                                                elif math.isinf(value_737):
                                                                                                                                                                    value_737 = ((1 << 64) - 1) if value_737 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_737 = int(value_737)
                                                                                                                                                                value_738 = int(value_737) & ((1 << 64) - 1)
                                                                                                                                                                if value_738 < 0 or value_738 >= len(value_734.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_739 = value_734.cells[value_738].get()
                                                                                                                                                                value_740 = 3.0 + value_739
                                                                                                                                                                value_741 = value_732 + value_740
                                                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_741
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                else:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_742 = local_t2p_l14429_1f2de884e2_701
                                                                                                                                                        if value_742:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                try:
                                                                                                                                                                    local_t2p_l14430_eb5b7af2d6_742 = 0.0
                                                                                                                                                                finally:
                                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    while True:
                                                                                                                                                                        try:
                                                                                                                                                                            value_744 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                            value_745 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                            if value_745 is None:
                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                            value_746 = value_745.get()
                                                                                                                                                                            value_747 = (value_746._fields[0].get() if value_746._addressed & (1 << 0) else value_746._fields[0])
                                                                                                                                                                            if value_747 is None:
                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                            value_748 = value_747.get()
                                                                                                                                                                            value_749 = len(value_748.cells)
                                                                                                                                                                            value_750 = int(value_749) & ((1 << 64) - 1)
                                                                                                                                                                            value_751 = float(value_750)
                                                                                                                                                                            value_752 = value_744 < value_751
                                                                                                                                                                            value_753 = value_752
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                                        if not value_753:
                                                                                                                                                                            break
                                                                                                                                                                        try:
                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                value_754 = local_t2p_l14426_0942107fca_646.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_754)
                                                                                                                                                                                if value_754 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_755 = value_754.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_755)
                                                                                                                                                                                value_756 = (value_755._fields[0].get() if value_755._addressed & (1 << 0) else value_755._fields[0])
                                                                                                                                                                                _stmt_stack[-1].append(value_756)
                                                                                                                                                                                if value_756 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_757 = value_756.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_757)
                                                                                                                                                                                value_758 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                value_759 = value_758
                                                                                                                                                                                if math.isnan(value_759):
                                                                                                                                                                                    value_759 = 0
                                                                                                                                                                                elif math.isinf(value_759):
                                                                                                                                                                                    value_759 = ((1 << 64) - 1) if value_759 > 0 else 0
                                                                                                                                                                                else:
                                                                                                                                                                                    value_759 = int(value_759)
                                                                                                                                                                                value_760 = int(value_759) & ((1 << 64) - 1)
                                                                                                                                                                                if value_760 < 0 or value_760 >= len(value_757.cells):
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_761 = value_757.cells[value_760].get()
                                                                                                                                                                                value_762 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_762)
                                                                                                                                                                                if value_762 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_763 = value_762.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_763)
                                                                                                                                                                                value_764 = (value_763._fields[0].get() if value_763._addressed & (1 << 0) else value_763._fields[0])
                                                                                                                                                                                _stmt_stack[-1].append(value_764)
                                                                                                                                                                                if value_764 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_765 = value_764.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_765)
                                                                                                                                                                                value_766 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                value_767 = value_766
                                                                                                                                                                                if math.isnan(value_767):
                                                                                                                                                                                    value_767 = 0
                                                                                                                                                                                elif math.isinf(value_767):
                                                                                                                                                                                    value_767 = ((1 << 64) - 1) if value_767 > 0 else 0
                                                                                                                                                                                else:
                                                                                                                                                                                    value_767 = int(value_767)
                                                                                                                                                                                value_768 = int(value_767) & ((1 << 64) - 1)
                                                                                                                                                                                if value_768 < 0 or value_768 >= len(value_765.cells):
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_769 = value_765.cells[value_768].get()
                                                                                                                                                                                value_770 = value_761 != value_769
                                                                                                                                                                                if value_770:
                                                                                                                                                                                    def value_771():
                                                                                                                                                                                        nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14429_1f2de884e2_701, local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                                            value_772 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_772)
                                                                                                                                                                                            value_773 = _Cell(value_772)
                                                                                                                                                                                            _stmt_stack[-1].append(value_773)
                                                                                                                                                                                            value_774 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                            value_775 = _Cell(value_774)
                                                                                                                                                                                            _stmt_stack[-1].append(value_775)
                                                                                                                                                                                            value_776 = local_t2p_l14426_0942107fca_646.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_776)
                                                                                                                                                                                            if value_776 is None:
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_777 = value_776.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_777)
                                                                                                                                                                                            value_778 = (value_777._fields[0].get() if value_777._addressed & (1 << 0) else value_777._fields[0])
                                                                                                                                                                                            _stmt_stack[-1].append(value_778)
                                                                                                                                                                                            if value_778 is None:
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_779 = value_778.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_779)
                                                                                                                                                                                            value_780 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                            value_781 = value_780
                                                                                                                                                                                            if math.isnan(value_781):
                                                                                                                                                                                                value_781 = 0
                                                                                                                                                                                            elif math.isinf(value_781):
                                                                                                                                                                                                value_781 = ((1 << 64) - 1) if value_781 > 0 else 0
                                                                                                                                                                                            else:
                                                                                                                                                                                                value_781 = int(value_781)
                                                                                                                                                                                            value_782 = int(value_781) & ((1 << 64) - 1)
                                                                                                                                                                                            if value_782 < 0 or value_782 >= len(value_779.cells):
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_783 = value_779.cells[value_782].get()
                                                                                                                                                                                            value_784 = _Cell(value_783)
                                                                                                                                                                                            _stmt_stack[-1].append(value_784)
                                                                                                                                                                                            value_785 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_773, value_775, value_784)
                                                                                                                                                                                    value_771()
                                                                                                                                                                                else:
                                                                                                                                                                                    pass
                                                                                                                                                                        except _Continue:
                                                                                                                                                                            pass
                                                                                                                                                                        except _Break:
                                                                                                                                                                            break
                                                                                                                                                                        try:
                                                                                                                                                                            try:
                                                                                                                                                                                value_786 = local_t2p_l14430_eb5b7af2d6_742
                                                                                                                                                                                value_787 = value_786 + 1.0
                                                                                                                                                                                local_t2p_l14430_eb5b7af2d6_742 = value_787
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
                                                                                                                                                                value_788 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                value_789 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                if value_789 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_790 = value_789.get()
                                                                                                                                                                value_791 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                value_792 = value_791 + 2.0
                                                                                                                                                                value_793 = value_792
                                                                                                                                                                if math.isnan(value_793):
                                                                                                                                                                    value_793 = 0
                                                                                                                                                                elif math.isinf(value_793):
                                                                                                                                                                    value_793 = ((1 << 64) - 1) if value_793 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_793 = int(value_793)
                                                                                                                                                                value_794 = int(value_793) & ((1 << 64) - 1)
                                                                                                                                                                if value_794 < 0 or value_794 >= len(value_790.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_795 = value_790.cells[value_794].get()
                                                                                                                                                                value_796 = 3.0 + value_795
                                                                                                                                                                value_797 = value_788 + value_796
                                                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_797
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                        else:
                                                                                                                                                            try:
                                                                                                                                                                local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                    value_626()
                                                                                                                                else:
                                                                                                                                    def value_798():
                                                                                                                                        nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_799 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                            value_800 = value_799 == 12.0
                                                                                                                                            if value_800:
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    try:
                                                                                                                                                        value_801 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                        if value_801 is None:
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_802 = value_801.get()
                                                                                                                                                        value_803 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                        value_804 = value_803 + 1.0
                                                                                                                                                        value_805 = value_804
                                                                                                                                                        if math.isnan(value_805):
                                                                                                                                                            value_805 = 0
                                                                                                                                                        elif math.isinf(value_805):
                                                                                                                                                            value_805 = ((1 << 64) - 1) if value_805 > 0 else 0
                                                                                                                                                        else:
                                                                                                                                                            value_805 = int(value_805)
                                                                                                                                                        value_806 = int(value_805) & ((1 << 64) - 1)
                                                                                                                                                        if value_806 < 0 or value_806 >= len(value_802.cells):
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_807 = value_802.cells[value_806].get()
                                                                                                                                                        local_t2p_l14431_adc94363ed_807 = value_807
                                                                                                                                                    finally:
                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        while True:
                                                                                                                                                            try:
                                                                                                                                                                value_809 = local_t2p_l14431_adc94363ed_807
                                                                                                                                                                value_810 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                if value_810 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_811 = value_810.get()
                                                                                                                                                                value_812 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                value_813 = value_812 + 2.0
                                                                                                                                                                value_814 = value_813
                                                                                                                                                                if math.isnan(value_814):
                                                                                                                                                                    value_814 = 0
                                                                                                                                                                elif math.isinf(value_814):
                                                                                                                                                                    value_814 = ((1 << 64) - 1) if value_814 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_814 = int(value_814)
                                                                                                                                                                value_815 = int(value_814) & ((1 << 64) - 1)
                                                                                                                                                                if value_815 < 0 or value_815 >= len(value_811.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_816 = value_811.cells[value_815].get()
                                                                                                                                                                value_817 = value_809 < value_816
                                                                                                                                                                value_818 = value_817
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            if not value_818:
                                                                                                                                                                break
                                                                                                                                                            try:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_819 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_819)
                                                                                                                                                                    value_820 = _Cell(value_819)
                                                                                                                                                                    _stmt_stack[-1].append(value_820)
                                                                                                                                                                    value_821 = local_t2p_l14431_adc94363ed_807
                                                                                                                                                                    value_822 = _Cell(value_821)
                                                                                                                                                                    _stmt_stack[-1].append(value_822)
                                                                                                                                                                    value_823 = -(1.0)
                                                                                                                                                                    value_824 = _Cell(value_823)
                                                                                                                                                                    _stmt_stack[-1].append(value_824)
                                                                                                                                                                    value_825 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_820, value_822, value_824)
                                                                                                                                                            except _Continue:
                                                                                                                                                                pass
                                                                                                                                                            except _Break:
                                                                                                                                                                break
                                                                                                                                                            try:
                                                                                                                                                                try:
                                                                                                                                                                    value_826 = local_t2p_l14431_adc94363ed_807
                                                                                                                                                                    value_827 = value_826 + 1.0
                                                                                                                                                                    local_t2p_l14431_adc94363ed_807 = value_827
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
                                                                                                                                                    value_828 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                    value_829 = value_828 + 3.0
                                                                                                                                                    local_t2p_l14404_5ea9018c5e_22 = value_829
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                            else:
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    value_830 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                    value_831 = value_830 == 13.0
                                                                                                                                                    if value_831:
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_832 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                            _stmt_stack[-1].append(value_832)
                                                                                                                                                            value_833 = _Cell(value_832)
                                                                                                                                                            _stmt_stack[-1].append(value_833)
                                                                                                                                                            value_834 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                            _stmt_stack[-1].append(value_834)
                                                                                                                                                            if value_834 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_835 = value_834.get()
                                                                                                                                                            _stmt_stack[-1].append(value_835)
                                                                                                                                                            value_836 = (value_835._fields[0].get() if value_835._addressed & (1 << 0) else value_835._fields[0])
                                                                                                                                                            _stmt_stack[-1].append(value_836)
                                                                                                                                                            if value_836 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_837 = value_836.get()
                                                                                                                                                            _stmt_stack[-1].append(value_837)
                                                                                                                                                            value_838 = len(value_837.cells)
                                                                                                                                                            value_839 = int(value_838) & ((1 << 64) - 1)
                                                                                                                                                            value_840 = float(value_839)
                                                                                                                                                            value_841 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                            _stmt_stack[-1].append(value_841)
                                                                                                                                                            if value_841 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_842 = value_841.get()
                                                                                                                                                            _stmt_stack[-1].append(value_842)
                                                                                                                                                            value_843 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                            value_844 = value_843 + 1.0
                                                                                                                                                            value_845 = value_844
                                                                                                                                                            if math.isnan(value_845):
                                                                                                                                                                value_845 = 0
                                                                                                                                                            elif math.isinf(value_845):
                                                                                                                                                                value_845 = ((1 << 64) - 1) if value_845 > 0 else 0
                                                                                                                                                            else:
                                                                                                                                                                value_845 = int(value_845)
                                                                                                                                                            value_846 = int(value_845) & ((1 << 64) - 1)
                                                                                                                                                            if value_846 < 0 or value_846 >= len(value_842.cells):
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_847 = value_842.cells[value_846].get()
                                                                                                                                                            value_848 = value_840 + value_847
                                                                                                                                                            value_849 = _Cell(value_848)
                                                                                                                                                            _stmt_stack[-1].append(value_849)
                                                                                                                                                            value_850 = local_t2p_l14405_81629d957c_24
                                                                                                                                                            value_851 = _Cell(value_850)
                                                                                                                                                            _stmt_stack[-1].append(value_851)
                                                                                                                                                            value_852 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_833, value_849, value_851)
                                                                                                                                                        try:
                                                                                                                                                            value_853 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                            value_854 = value_853 + 2.0
                                                                                                                                                            local_t2p_l14404_5ea9018c5e_22 = value_854
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                    else:
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_855 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                            value_856 = value_855 == 14.0
                                                                                                                                                            if value_856:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_857 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_857)
                                                                                                                                                                    if value_857 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_858 = value_857.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_858)
                                                                                                                                                                    value_859 = (value_858._fields[1].get() if value_858._addressed & (1 << 1) else value_858._fields[1])
                                                                                                                                                                    _stmt_stack[-1].append(value_859)
                                                                                                                                                                    if value_859 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_860 = value_859.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_860)
                                                                                                                                                                    value_861 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_861)
                                                                                                                                                                    if value_861 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_862 = value_861.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_862)
                                                                                                                                                                    value_863 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                    value_864 = value_863 + 1.0
                                                                                                                                                                    value_865 = value_864
                                                                                                                                                                    if math.isnan(value_865):
                                                                                                                                                                        value_865 = 0
                                                                                                                                                                    elif math.isinf(value_865):
                                                                                                                                                                        value_865 = ((1 << 64) - 1) if value_865 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_865 = int(value_865)
                                                                                                                                                                    value_866 = int(value_865) & ((1 << 64) - 1)
                                                                                                                                                                    if value_866 < 0 or value_866 >= len(value_862.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_867 = value_862.cells[value_866].get()
                                                                                                                                                                    value_868 = value_867
                                                                                                                                                                    if math.isnan(value_868):
                                                                                                                                                                        value_868 = 0
                                                                                                                                                                    elif math.isinf(value_868):
                                                                                                                                                                        value_868 = ((1 << 64) - 1) if value_868 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_868 = int(value_868)
                                                                                                                                                                    value_869 = int(value_868) & ((1 << 64) - 1)
                                                                                                                                                                    if value_869 < 0 or value_869 >= len(value_860.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_870 = value_860.cells[value_869].get()
                                                                                                                                                                    value_871 = local_t2p_l14405_81629d957c_24
                                                                                                                                                                    value_872 = value_870 == value_871
                                                                                                                                                                    if value_872:
                                                                                                                                                                        try:
                                                                                                                                                                            local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                                    else:
                                                                                                                                                                        try:
                                                                                                                                                                            value_873 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                            value_874 = value_873 + 2.0
                                                                                                                                                                            local_t2p_l14404_5ea9018c5e_22 = value_874
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                            else:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_875 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                    value_876 = value_875 == 16.0
                                                                                                                                                                    if value_876:
                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                            value_877 = local_t2p_l14405_81629d957c_24
                                                                                                                                                                            value_878 = local_t2p_l14399_76e413b2f7_5.get()
                                                                                                                                                                            value_879 = value_877 == value_878
                                                                                                                                                                            if value_879:
                                                                                                                                                                                def value_880():
                                                                                                                                                                                    nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                                                                    try:
                                                                                                                                                                                        value_881 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                        value_882 = value_881 + 1.0
                                                                                                                                                                                        local_t2p_l14404_5ea9018c5e_22 = value_882
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_880()
                                                                                                                                                                            else:
                                                                                                                                                                                def value_883():
                                                                                                                                                                                    nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                                                                    try:
                                                                                                                                                                                        local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_883()
                                                                                                                                                                    else:
                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                            value_884 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                            value_885 = value_884 == 19.0
                                                                                                                                                                            if value_885:
                                                                                                                                                                                def value_886():
                                                                                                                                                                                    nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                        value_887 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_887)
                                                                                                                                                                                        value_888 = _Cell(value_887)
                                                                                                                                                                                        _stmt_stack[-1].append(value_888)
                                                                                                                                                                                        value_889 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_889)
                                                                                                                                                                                        if value_889 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_890 = value_889.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_890)
                                                                                                                                                                                        value_891 = (value_890._fields[0].get() if value_890._addressed & (1 << 0) else value_890._fields[0])
                                                                                                                                                                                        _stmt_stack[-1].append(value_891)
                                                                                                                                                                                        if value_891 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_892 = value_891.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_892)
                                                                                                                                                                                        value_893 = len(value_892.cells)
                                                                                                                                                                                        value_894 = int(value_893) & ((1 << 64) - 1)
                                                                                                                                                                                        value_895 = float(value_894)
                                                                                                                                                                                        value_896 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_896)
                                                                                                                                                                                        if value_896 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_897 = value_896.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_897)
                                                                                                                                                                                        value_898 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                        value_899 = value_898 + 1.0
                                                                                                                                                                                        value_900 = value_899
                                                                                                                                                                                        if math.isnan(value_900):
                                                                                                                                                                                            value_900 = 0
                                                                                                                                                                                        elif math.isinf(value_900):
                                                                                                                                                                                            value_900 = ((1 << 64) - 1) if value_900 > 0 else 0
                                                                                                                                                                                        else:
                                                                                                                                                                                            value_900 = int(value_900)
                                                                                                                                                                                        value_901 = int(value_900) & ((1 << 64) - 1)
                                                                                                                                                                                        if value_901 < 0 or value_901 >= len(value_897.cells):
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_902 = value_897.cells[value_901].get()
                                                                                                                                                                                        value_903 = value_895 + value_902
                                                                                                                                                                                        value_904 = _Cell(value_903)
                                                                                                                                                                                        _stmt_stack[-1].append(value_904)
                                                                                                                                                                                        value_905 = _Cell(0.0)
                                                                                                                                                                                        _stmt_stack[-1].append(value_905)
                                                                                                                                                                                        value_906 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_888, value_904, value_905)
                                                                                                                                                                                    try:
                                                                                                                                                                                        value_907 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                        value_908 = value_907 + 2.0
                                                                                                                                                                                        local_t2p_l14404_5ea9018c5e_22 = value_908
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_886()
                                                                                                                                                                            else:
                                                                                                                                                                                def value_909():
                                                                                                                                                                                    nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                        value_910 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                                        value_911 = value_910 == 20.0
                                                                                                                                                                                        if value_911:
                                                                                                                                                                                            try:
                                                                                                                                                                                                value_912 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                if value_912 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_913 = value_912.get()
                                                                                                                                                                                                value_914 = (value_913._fields[1].get() if value_913._addressed & (1 << 1) else value_913._fields[1])
                                                                                                                                                                                                if value_914 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_915 = value_914.get()
                                                                                                                                                                                                value_916 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                if value_916 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_917 = value_916.get()
                                                                                                                                                                                                value_918 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                value_919 = value_918 + 1.0
                                                                                                                                                                                                value_920 = value_919
                                                                                                                                                                                                if math.isnan(value_920):
                                                                                                                                                                                                    value_920 = 0
                                                                                                                                                                                                elif math.isinf(value_920):
                                                                                                                                                                                                    value_920 = ((1 << 64) - 1) if value_920 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_920 = int(value_920)
                                                                                                                                                                                                value_921 = int(value_920) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_921 < 0 or value_921 >= len(value_917.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_922 = value_917.cells[value_921].get()
                                                                                                                                                                                                value_923 = value_922
                                                                                                                                                                                                if math.isnan(value_923):
                                                                                                                                                                                                    value_923 = 0
                                                                                                                                                                                                elif math.isinf(value_923):
                                                                                                                                                                                                    value_923 = ((1 << 64) - 1) if value_923 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_923 = int(value_923)
                                                                                                                                                                                                value_924 = int(value_923) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_924 < 0 or value_924 >= len(value_915.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_925 = value_915.cells[value_924].get()
                                                                                                                                                                                                local_t2p_l14432_f7c769f15a_925 = value_925
                                                                                                                                                                                            finally:
                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                value_927 = local_t2p_l14432_f7c769f15a_925
                                                                                                                                                                                                value_928 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                _stmt_stack[-1].append(value_928)
                                                                                                                                                                                                if value_928 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_929 = value_928.get()
                                                                                                                                                                                                _stmt_stack[-1].append(value_929)
                                                                                                                                                                                                value_930 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                value_931 = value_930 + 2.0
                                                                                                                                                                                                value_932 = value_931
                                                                                                                                                                                                if math.isnan(value_932):
                                                                                                                                                                                                    value_932 = 0
                                                                                                                                                                                                elif math.isinf(value_932):
                                                                                                                                                                                                    value_932 = ((1 << 64) - 1) if value_932 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_932 = int(value_932)
                                                                                                                                                                                                value_933 = int(value_932) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_933 < 0 or value_933 >= len(value_929.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_934 = value_929.cells[value_933].get()
                                                                                                                                                                                                value_935 = value_927 < value_934
                                                                                                                                                                                                if value_935:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        value_936 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                        value_937 = value_936 + 6.0
                                                                                                                                                                                                        local_t2p_l14404_5ea9018c5e_22 = value_937
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                                else:
                                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                                        value_938 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_938)
                                                                                                                                                                                                        if value_938 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_939 = value_938.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_939)
                                                                                                                                                                                                        value_940 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                        value_941 = value_940 + 3.0
                                                                                                                                                                                                        value_942 = value_941
                                                                                                                                                                                                        if math.isnan(value_942):
                                                                                                                                                                                                            value_942 = 0
                                                                                                                                                                                                        elif math.isinf(value_942):
                                                                                                                                                                                                            value_942 = ((1 << 64) - 1) if value_942 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_942 = int(value_942)
                                                                                                                                                                                                        value_943 = int(value_942) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_943 < 0 or value_943 >= len(value_939.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_944 = value_939.cells[value_943].get()
                                                                                                                                                                                                        value_945 = value_944 >= 0.0
                                                                                                                                                                                                        value_946 = value_945
                                                                                                                                                                                                        if value_945:
                                                                                                                                                                                                            value_947 = local_t2p_l14432_f7c769f15a_925
                                                                                                                                                                                                            value_948 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_948)
                                                                                                                                                                                                            if value_948 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_949 = value_948.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_949)
                                                                                                                                                                                                            value_950 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                            value_951 = value_950 + 3.0
                                                                                                                                                                                                            value_952 = value_951
                                                                                                                                                                                                            if math.isnan(value_952):
                                                                                                                                                                                                                value_952 = 0
                                                                                                                                                                                                            elif math.isinf(value_952):
                                                                                                                                                                                                                value_952 = ((1 << 64) - 1) if value_952 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_952 = int(value_952)
                                                                                                                                                                                                            value_953 = int(value_952) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_953 < 0 or value_953 >= len(value_949.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_954 = value_949.cells[value_953].get()
                                                                                                                                                                                                            value_955 = value_947 >= value_954
                                                                                                                                                                                                            value_946 = value_955
                                                                                                                                                                                                        if value_946:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_956 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_957 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                if value_957 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_958 = value_957.get()
                                                                                                                                                                                                                value_959 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_960 = value_959 + 5.0
                                                                                                                                                                                                                value_961 = value_960
                                                                                                                                                                                                                if math.isnan(value_961):
                                                                                                                                                                                                                    value_961 = 0
                                                                                                                                                                                                                elif math.isinf(value_961):
                                                                                                                                                                                                                    value_961 = ((1 << 64) - 1) if value_961 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_961 = int(value_961)
                                                                                                                                                                                                                value_962 = int(value_961) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_962 < 0 or value_962 >= len(value_958.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_963 = value_958.cells[value_962].get()
                                                                                                                                                                                                                value_964 = value_956 + value_963
                                                                                                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_964
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_965 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                if value_965 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_966 = value_965.get()
                                                                                                                                                                                                                value_967 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_968 = value_967 + 4.0
                                                                                                                                                                                                                value_969 = value_968
                                                                                                                                                                                                                if math.isnan(value_969):
                                                                                                                                                                                                                    value_969 = 0
                                                                                                                                                                                                                elif math.isinf(value_969):
                                                                                                                                                                                                                    value_969 = ((1 << 64) - 1) if value_969 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_969 = int(value_969)
                                                                                                                                                                                                                value_970 = int(value_969) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_970 < 0 or value_970 >= len(value_966.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_971 = value_966.cells[value_970].get()
                                                                                                                                                                                                                value_972 = value_971 == 1.0
                                                                                                                                                                                                                local_t2p_l14433_2cc9476d73_972 = value_972
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_974 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_974)
                                                                                                                                                                                                                if value_974 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_975 = value_974.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_975)
                                                                                                                                                                                                                value_976 = (value_975._fields[2].get() if value_975._addressed & (1 << 2) else value_975._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_976)
                                                                                                                                                                                                                if value_976 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_977 = value_976.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_977)
                                                                                                                                                                                                                value_978 = local_t2p_l14433_2cc9476d73_972
                                                                                                                                                                                                                if value_978:
                                                                                                                                                                                                                    value_980 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                    value_981 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_981)
                                                                                                                                                                                                                    if value_981 is None:
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_982 = value_981.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_982)
                                                                                                                                                                                                                    value_983 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                    value_984 = value_983 + 5.0
                                                                                                                                                                                                                    value_985 = value_984
                                                                                                                                                                                                                    if math.isnan(value_985):
                                                                                                                                                                                                                        value_985 = 0
                                                                                                                                                                                                                    elif math.isinf(value_985):
                                                                                                                                                                                                                        value_985 = ((1 << 64) - 1) if value_985 > 0 else 0
                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                        value_985 = int(value_985)
                                                                                                                                                                                                                    value_986 = int(value_985) & ((1 << 64) - 1)
                                                                                                                                                                                                                    if value_986 < 0 or value_986 >= len(value_982.cells):
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_987 = value_982.cells[value_986].get()
                                                                                                                                                                                                                    value_988 = value_980 + value_987
                                                                                                                                                                                                                    value_979 = value_988
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_989 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                    value_990 = value_989 + 6.0
                                                                                                                                                                                                                    value_979 = value_990
                                                                                                                                                                                                                value_991 = value_977.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_977.cells.append(_Cell(value_979))
                                                                                                                                                                                                                    value_992 = len(value_977.cells)
                                                                                                                                                                                                                    value_977.capacity = value_991 if value_992 <= value_991 else max(value_992, max(1, value_991 * 2))
                                                                                                                                                                                                                    if value_977.capacity != value_991:
                                                                                                                                                                                                                        value_977.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_993 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_993)
                                                                                                                                                                                                                if value_993 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_994 = value_993.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_994)
                                                                                                                                                                                                                value_995 = (value_994._fields[2].get() if value_994._addressed & (1 << 2) else value_994._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_995)
                                                                                                                                                                                                                if value_995 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_996 = value_995.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_996)
                                                                                                                                                                                                                value_997 = local_t2p_l14405_81629d957c_24
                                                                                                                                                                                                                value_998 = value_996.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_996.cells.append(_Cell(value_997))
                                                                                                                                                                                                                    value_999 = len(value_996.cells)
                                                                                                                                                                                                                    value_996.capacity = value_998 if value_999 <= value_998 else max(value_999, max(1, value_998 * 2))
                                                                                                                                                                                                                    if value_996.capacity != value_998:
                                                                                                                                                                                                                        value_996.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1000 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1000)
                                                                                                                                                                                                                if value_1000 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1001 = value_1000.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1001)
                                                                                                                                                                                                                value_1002 = (value_1001._fields[2].get() if value_1001._addressed & (1 << 2) else value_1001._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1002)
                                                                                                                                                                                                                if value_1002 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1003 = value_1002.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1003)
                                                                                                                                                                                                                value_1004 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1004)
                                                                                                                                                                                                                if value_1004 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1005 = value_1004.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1005)
                                                                                                                                                                                                                value_1006 = (value_1005._fields[3].get() if value_1005._addressed & (1 << 3) else value_1005._fields[3])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1006)
                                                                                                                                                                                                                if value_1006 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1007 = value_1006.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1007)
                                                                                                                                                                                                                value_1008 = len(value_1007.cells)
                                                                                                                                                                                                                value_1009 = int(value_1008) & ((1 << 64) - 1)
                                                                                                                                                                                                                value_1010 = float(value_1009)
                                                                                                                                                                                                                value_1011 = value_1003.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_1003.cells.append(_Cell(value_1010))
                                                                                                                                                                                                                    value_1012 = len(value_1003.cells)
                                                                                                                                                                                                                    value_1003.capacity = value_1011 if value_1012 <= value_1011 else max(value_1012, max(1, value_1011 * 2))
                                                                                                                                                                                                                    if value_1003.capacity != value_1011:
                                                                                                                                                                                                                        value_1003.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1013 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_1014 = local_t2p_l14433_2cc9476d73_972
                                                                                                                                                                                                                if value_1014:
                                                                                                                                                                                                                    value_1015 = 6.0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1016 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1016)
                                                                                                                                                                                                                    if value_1016 is None:
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1017 = value_1016.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1017)
                                                                                                                                                                                                                    value_1018 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                    value_1019 = value_1018 + 5.0
                                                                                                                                                                                                                    value_1020 = value_1019
                                                                                                                                                                                                                    if math.isnan(value_1020):
                                                                                                                                                                                                                        value_1020 = 0
                                                                                                                                                                                                                    elif math.isinf(value_1020):
                                                                                                                                                                                                                        value_1020 = ((1 << 64) - 1) if value_1020 > 0 else 0
                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                        value_1020 = int(value_1020)
                                                                                                                                                                                                                    value_1021 = int(value_1020) & ((1 << 64) - 1)
                                                                                                                                                                                                                    if value_1021 < 0 or value_1021 >= len(value_1017.cells):
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1022 = value_1017.cells[value_1021].get()
                                                                                                                                                                                                                    value_1015 = value_1022
                                                                                                                                                                                                                value_1023 = value_1013 + value_1015
                                                                                                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_1023
                                                                                                                                                                                        else:
                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                value_1024 = local_t2p_l14406_53aa94e71e_32
                                                                                                                                                                                                value_1025 = value_1024 == 21.0
                                                                                                                                                                                                if value_1025:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        value_1026 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                        if value_1026 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1027 = value_1026.get()
                                                                                                                                                                                                        value_1028 = (value_1027._fields[1].get() if value_1027._addressed & (1 << 1) else value_1027._fields[1])
                                                                                                                                                                                                        if value_1028 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1029 = value_1028.get()
                                                                                                                                                                                                        value_1030 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                        if value_1030 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1031 = value_1030.get()
                                                                                                                                                                                                        value_1032 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                        value_1033 = value_1032 + 1.0
                                                                                                                                                                                                        value_1034 = value_1033
                                                                                                                                                                                                        if math.isnan(value_1034):
                                                                                                                                                                                                            value_1034 = 0
                                                                                                                                                                                                        elif math.isinf(value_1034):
                                                                                                                                                                                                            value_1034 = ((1 << 64) - 1) if value_1034 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1034 = int(value_1034)
                                                                                                                                                                                                        value_1035 = int(value_1034) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1035 < 0 or value_1035 >= len(value_1031.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1036 = value_1031.cells[value_1035].get()
                                                                                                                                                                                                        value_1037 = value_1036
                                                                                                                                                                                                        if math.isnan(value_1037):
                                                                                                                                                                                                            value_1037 = 0
                                                                                                                                                                                                        elif math.isinf(value_1037):
                                                                                                                                                                                                            value_1037 = ((1 << 64) - 1) if value_1037 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1037 = int(value_1037)
                                                                                                                                                                                                        value_1038 = int(value_1037) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1038 < 0 or value_1038 >= len(value_1029.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1039 = value_1029.cells[value_1038].get()
                                                                                                                                                                                                        local_t2p_l14434_558b068718_1039 = value_1039
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                                        value_1041 = local_t2p_l14434_558b068718_1039
                                                                                                                                                                                                        value_1042 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1042)
                                                                                                                                                                                                        if value_1042 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1043 = value_1042.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1043)
                                                                                                                                                                                                        value_1044 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                        value_1045 = value_1044 + 2.0
                                                                                                                                                                                                        value_1046 = value_1045
                                                                                                                                                                                                        if math.isnan(value_1046):
                                                                                                                                                                                                            value_1046 = 0
                                                                                                                                                                                                        elif math.isinf(value_1046):
                                                                                                                                                                                                            value_1046 = ((1 << 64) - 1) if value_1046 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1046 = int(value_1046)
                                                                                                                                                                                                        value_1047 = int(value_1046) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1047 < 0 or value_1047 >= len(value_1043.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1048 = value_1043.cells[value_1047].get()
                                                                                                                                                                                                        value_1049 = value_1041 >= value_1048
                                                                                                                                                                                                        value_1050 = value_1049
                                                                                                                                                                                                        if value_1049:
                                                                                                                                                                                                            value_1051 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1051)
                                                                                                                                                                                                            if value_1051 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1052 = value_1051.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1052)
                                                                                                                                                                                                            value_1053 = (value_1052._fields[1].get() if value_1052._addressed & (1 << 1) else value_1052._fields[1])
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1053)
                                                                                                                                                                                                            if value_1053 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1054 = value_1053.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1054)
                                                                                                                                                                                                            value_1055 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1055)
                                                                                                                                                                                                            if value_1055 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1056 = value_1055.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1056)
                                                                                                                                                                                                            value_1057 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                            value_1058 = value_1057 + 3.0
                                                                                                                                                                                                            value_1059 = value_1058
                                                                                                                                                                                                            if math.isnan(value_1059):
                                                                                                                                                                                                                value_1059 = 0
                                                                                                                                                                                                            elif math.isinf(value_1059):
                                                                                                                                                                                                                value_1059 = ((1 << 64) - 1) if value_1059 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_1059 = int(value_1059)
                                                                                                                                                                                                            value_1060 = int(value_1059) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_1060 < 0 or value_1060 >= len(value_1056.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1061 = value_1056.cells[value_1060].get()
                                                                                                                                                                                                            value_1062 = value_1061
                                                                                                                                                                                                            if math.isnan(value_1062):
                                                                                                                                                                                                                value_1062 = 0
                                                                                                                                                                                                            elif math.isinf(value_1062):
                                                                                                                                                                                                                value_1062 = ((1 << 64) - 1) if value_1062 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_1062 = int(value_1062)
                                                                                                                                                                                                            value_1063 = int(value_1062) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_1063 < 0 or value_1063 >= len(value_1054.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1064 = value_1054.cells[value_1063].get()
                                                                                                                                                                                                            value_1065 = local_t2p_l14405_81629d957c_24
                                                                                                                                                                                                            value_1066 = value_1064 == value_1065
                                                                                                                                                                                                            value_1050 = value_1066
                                                                                                                                                                                                        if value_1050:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1067 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1067)
                                                                                                                                                                                                                value_1068 = _Cell(value_1067)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1068)
                                                                                                                                                                                                                value_1069 = local_t2p_l14398_1bd604ddda_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1069)
                                                                                                                                                                                                                if value_1069 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1070 = value_1069.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1070)
                                                                                                                                                                                                                value_1071 = (value_1070._fields[0].get() if value_1070._addressed & (1 << 0) else value_1070._fields[0])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1071)
                                                                                                                                                                                                                if value_1071 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1072 = value_1071.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1072)
                                                                                                                                                                                                                value_1073 = len(value_1072.cells)
                                                                                                                                                                                                                value_1074 = int(value_1073) & ((1 << 64) - 1)
                                                                                                                                                                                                                value_1075 = float(value_1074)
                                                                                                                                                                                                                value_1076 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1076)
                                                                                                                                                                                                                if value_1076 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1077 = value_1076.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1077)
                                                                                                                                                                                                                value_1078 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_1079 = value_1078 + 1.0
                                                                                                                                                                                                                value_1080 = value_1079
                                                                                                                                                                                                                if math.isnan(value_1080):
                                                                                                                                                                                                                    value_1080 = 0
                                                                                                                                                                                                                elif math.isinf(value_1080):
                                                                                                                                                                                                                    value_1080 = ((1 << 64) - 1) if value_1080 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1080 = int(value_1080)
                                                                                                                                                                                                                value_1081 = int(value_1080) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1081 < 0 or value_1081 >= len(value_1077.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1082 = value_1077.cells[value_1081].get()
                                                                                                                                                                                                                value_1083 = value_1075 + value_1082
                                                                                                                                                                                                                value_1084 = _Cell(value_1083)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1084)
                                                                                                                                                                                                                value_1085 = local_t2p_l14434_558b068718_1039
                                                                                                                                                                                                                value_1086 = value_1085 + 1.0
                                                                                                                                                                                                                value_1087 = _Cell(value_1086)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1087)
                                                                                                                                                                                                                value_1088 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_1068, value_1084, value_1087)
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_1089 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_1090 = local_t2p_l14401_4f118a98ac_10.get()
                                                                                                                                                                                                                if value_1090 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1091 = value_1090.get()
                                                                                                                                                                                                                value_1092 = local_t2p_l14404_5ea9018c5e_22
                                                                                                                                                                                                                value_1093 = value_1092 + 4.0
                                                                                                                                                                                                                value_1094 = value_1093
                                                                                                                                                                                                                if math.isnan(value_1094):
                                                                                                                                                                                                                    value_1094 = 0
                                                                                                                                                                                                                elif math.isinf(value_1094):
                                                                                                                                                                                                                    value_1094 = ((1 << 64) - 1) if value_1094 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1094 = int(value_1094)
                                                                                                                                                                                                                value_1095 = int(value_1094) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1095 < 0 or value_1095 >= len(value_1091.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1096 = value_1091.cells[value_1095].get()
                                                                                                                                                                                                                value_1097 = value_1089 + value_1096
                                                                                                                                                                                                                local_t2p_l14404_5ea9018c5e_22 = value_1097
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                else:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        local_t2p_l14408_c03f63b158_45 = False
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_909()
                                                                                                                                    value_798()
                                                                                        value_316()
                                            value_90()
                            with _roots.heap.statement_context:
                                value_1098 = local_t2p_l14408_c03f63b158_45
                                value_1099 = not (value_1098)
                                if value_1099:
                                    _stmt_stack.append([])
                                    try:
                                        value_1100 = local_t2p_l14398_1bd604ddda_4.get()
                                        _stmt_stack[-1].append(value_1100)
                                        if value_1100 is None:
                                            raise PortableFault(1, None)
                                        value_1101 = value_1100.get()
                                        _stmt_stack[-1].append(value_1101)
                                        value_1102 = (value_1101._fields[2].get() if value_1101._addressed & (1 << 2) else value_1101._fields[2])
                                        _stmt_stack[-1].append(value_1102)
                                        if value_1102 is None:
                                            raise PortableFault(1, None)
                                        value_1103 = value_1102.get()
                                        _stmt_stack[-1].append(value_1103)
                                        value_1104 = len(value_1103.cells)
                                        value_1105 = int(value_1104) & ((1 << 64) - 1)
                                        value_1106 = float(value_1105)
                                        value_1107 = value_1106 == 0.0
                                        if value_1107:
                                            def value_1108():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45
                                                _stmt_stack.append([])
                                                try:
                                                    value_1109 = -(1.0)
                                                    return (value_1109,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_1108()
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
                                        value_1110 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1110 is None:
                                            raise PortableFault(1, None)
                                        value_1111 = value_1110.get()
                                        value_1112 = (value_1111._fields[2].get() if value_1111._addressed & (1 << 2) else value_1111._fields[2])
                                        if value_1112 is None:
                                            raise PortableFault(1, None)
                                        value_1113 = value_1112.get()
                                        value_1114 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1114 is None:
                                            raise PortableFault(1, None)
                                        value_1115 = value_1114.get()
                                        value_1116 = (value_1115._fields[2].get() if value_1115._addressed & (1 << 2) else value_1115._fields[2])
                                        if value_1116 is None:
                                            raise PortableFault(1, None)
                                        value_1117 = value_1116.get()
                                        value_1118 = len(value_1117.cells)
                                        value_1119 = int(value_1118) & ((1 << 64) - 1)
                                        value_1120 = float(value_1119)
                                        value_1121 = value_1120 - 1.0
                                        value_1122 = value_1121
                                        if math.isnan(value_1122):
                                            value_1122 = 0
                                        elif math.isinf(value_1122):
                                            value_1122 = ((1 << 64) - 1) if value_1122 > 0 else 0
                                        else:
                                            value_1122 = int(value_1122)
                                        value_1123 = int(value_1122) & ((1 << 64) - 1)
                                        if value_1123 < 0 or value_1123 >= len(value_1113.cells):
                                            raise PortableFault(1, None)
                                        value_1124 = value_1113.cells[value_1123].get()
                                        local_t2p_l14435_3a31a6d9b6_1124 = value_1124
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_1126 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1126 is None:
                                            raise PortableFault(1, None)
                                        value_1127 = value_1126.get()
                                        value_1128 = (value_1127._fields[2].get() if value_1127._addressed & (1 << 2) else value_1127._fields[2])
                                        if value_1128 is None:
                                            raise PortableFault(1, None)
                                        value_1129 = value_1128.get()
                                        value_1130 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1130 is None:
                                            raise PortableFault(1, None)
                                        value_1131 = value_1130.get()
                                        value_1132 = (value_1131._fields[2].get() if value_1131._addressed & (1 << 2) else value_1131._fields[2])
                                        if value_1132 is None:
                                            raise PortableFault(1, None)
                                        value_1133 = value_1132.get()
                                        value_1134 = len(value_1133.cells)
                                        value_1135 = int(value_1134) & ((1 << 64) - 1)
                                        value_1136 = float(value_1135)
                                        value_1137 = value_1136 - 2.0
                                        value_1138 = value_1137
                                        if math.isnan(value_1138):
                                            value_1138 = 0
                                        elif math.isinf(value_1138):
                                            value_1138 = ((1 << 64) - 1) if value_1138 > 0 else 0
                                        else:
                                            value_1138 = int(value_1138)
                                        value_1139 = int(value_1138) & ((1 << 64) - 1)
                                        if value_1139 < 0 or value_1139 >= len(value_1129.cells):
                                            raise PortableFault(1, None)
                                        value_1140 = value_1129.cells[value_1139].get()
                                        local_t2p_l14405_81629d957c_24 = value_1140
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_1141 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1141 is None:
                                            raise PortableFault(1, None)
                                        value_1142 = value_1141.get()
                                        value_1143 = (value_1142._fields[2].get() if value_1142._addressed & (1 << 2) else value_1142._fields[2])
                                        if value_1143 is None:
                                            raise PortableFault(1, None)
                                        value_1144 = value_1143.get()
                                        value_1145 = local_t2p_l14398_1bd604ddda_4.get()
                                        if value_1145 is None:
                                            raise PortableFault(1, None)
                                        value_1146 = value_1145.get()
                                        value_1147 = (value_1146._fields[2].get() if value_1146._addressed & (1 << 2) else value_1146._fields[2])
                                        if value_1147 is None:
                                            raise PortableFault(1, None)
                                        value_1148 = value_1147.get()
                                        value_1149 = len(value_1148.cells)
                                        value_1150 = int(value_1149) & ((1 << 64) - 1)
                                        value_1151 = float(value_1150)
                                        value_1152 = value_1151 - 3.0
                                        value_1153 = value_1152
                                        if math.isnan(value_1153):
                                            value_1153 = 0
                                        elif math.isinf(value_1153):
                                            value_1153 = ((1 << 64) - 1) if value_1153 > 0 else 0
                                        else:
                                            value_1153 = int(value_1153)
                                        value_1154 = int(value_1153) & ((1 << 64) - 1)
                                        if value_1154 < 0 or value_1154 >= len(value_1144.cells):
                                            raise PortableFault(1, None)
                                        value_1155 = value_1144.cells[value_1154].get()
                                        local_t2p_l14404_5ea9018c5e_22 = value_1155
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_1156 = local_t2p_l14398_1bd604ddda_4.get()
                                        _stmt_stack[-1].append(value_1156)
                                        if value_1156 is None:
                                            raise PortableFault(1, None)
                                        value_1157 = value_1156.get()
                                        _stmt_stack[-1].append(value_1157)
                                        value_1158 = (value_1157._fields[2].get() if value_1157._addressed & (1 << 2) else value_1157._fields[2])
                                        _stmt_stack[-1].append(value_1158)
                                        if value_1158 is None:
                                            raise PortableFault(1, None)
                                        value_1159 = value_1158.get()
                                        _stmt_stack[-1].append(value_1159)
                                        value_1160 = len(value_1159.cells)
                                        value_1161 = int(value_1160) & ((1 << 64) - 1)
                                        value_1162 = value_1161 > 0
                                        if value_1162:
                                            def value_1163():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14435_3a31a6d9b6_1124
                                                with _roots.heap.statement_context:
                                                    value_1164 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1164)
                                                    if value_1164 is None:
                                                        raise PortableFault(1, None)
                                                    value_1165 = value_1164.get()
                                                    _stmt_stack[-1].append(value_1165)
                                                    value_1166 = (value_1165._fields[2].get() if value_1165._addressed & (1 << 2) else value_1165._fields[2])
                                                    _stmt_stack[-1].append(value_1166)
                                                    value_1167 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1167)
                                                    if value_1167 is None:
                                                        raise PortableFault(1, None)
                                                    value_1168 = value_1167.get()
                                                    _stmt_stack[-1].append(value_1168)
                                                    value_1169 = (value_1168._fields[2].get() if value_1168._addressed & (1 << 2) else value_1168._fields[2])
                                                    _stmt_stack[-1].append(value_1169)
                                                    if value_1169 is None:
                                                        raise PortableFault(1, None)
                                                    value_1170 = value_1169.get()
                                                    _stmt_stack[-1].append(value_1170)
                                                    value_1171 = len(value_1170.cells)
                                                    value_1172 = int(value_1171) & ((1 << 64) - 1)
                                                    value_1173 = value_1172 - 1
                                                    value_1174 = int(value_1173) & ((1 << 64) - 1)
                                                    if value_1166 is None:
                                                        raise PortableFault(1, None)
                                                    value_1175 = value_1166.get()
                                                    _stmt_stack[-1].append(value_1175)
                                                    if value_1174 < 0 or value_1174 > len(value_1175.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1176 in value_1175.cells[value_1174:]:
                                                        value_1176.clear()
                                                    del value_1175.cells[value_1174:]
                                            value_1163()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_1177 = local_t2p_l14398_1bd604ddda_4.get()
                                        _stmt_stack[-1].append(value_1177)
                                        if value_1177 is None:
                                            raise PortableFault(1, None)
                                        value_1178 = value_1177.get()
                                        _stmt_stack[-1].append(value_1178)
                                        value_1179 = (value_1178._fields[2].get() if value_1178._addressed & (1 << 2) else value_1178._fields[2])
                                        _stmt_stack[-1].append(value_1179)
                                        if value_1179 is None:
                                            raise PortableFault(1, None)
                                        value_1180 = value_1179.get()
                                        _stmt_stack[-1].append(value_1180)
                                        value_1181 = len(value_1180.cells)
                                        value_1182 = int(value_1181) & ((1 << 64) - 1)
                                        value_1183 = value_1182 > 0
                                        if value_1183:
                                            def value_1184():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14435_3a31a6d9b6_1124
                                                with _roots.heap.statement_context:
                                                    value_1185 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1185)
                                                    if value_1185 is None:
                                                        raise PortableFault(1, None)
                                                    value_1186 = value_1185.get()
                                                    _stmt_stack[-1].append(value_1186)
                                                    value_1187 = (value_1186._fields[2].get() if value_1186._addressed & (1 << 2) else value_1186._fields[2])
                                                    _stmt_stack[-1].append(value_1187)
                                                    value_1188 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1188)
                                                    if value_1188 is None:
                                                        raise PortableFault(1, None)
                                                    value_1189 = value_1188.get()
                                                    _stmt_stack[-1].append(value_1189)
                                                    value_1190 = (value_1189._fields[2].get() if value_1189._addressed & (1 << 2) else value_1189._fields[2])
                                                    _stmt_stack[-1].append(value_1190)
                                                    if value_1190 is None:
                                                        raise PortableFault(1, None)
                                                    value_1191 = value_1190.get()
                                                    _stmt_stack[-1].append(value_1191)
                                                    value_1192 = len(value_1191.cells)
                                                    value_1193 = int(value_1192) & ((1 << 64) - 1)
                                                    value_1194 = value_1193 - 1
                                                    value_1195 = int(value_1194) & ((1 << 64) - 1)
                                                    if value_1187 is None:
                                                        raise PortableFault(1, None)
                                                    value_1196 = value_1187.get()
                                                    _stmt_stack[-1].append(value_1196)
                                                    if value_1195 < 0 or value_1195 > len(value_1196.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1197 in value_1196.cells[value_1195:]:
                                                        value_1197.clear()
                                                    del value_1196.cells[value_1195:]
                                            value_1184()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_1198 = local_t2p_l14398_1bd604ddda_4.get()
                                        _stmt_stack[-1].append(value_1198)
                                        if value_1198 is None:
                                            raise PortableFault(1, None)
                                        value_1199 = value_1198.get()
                                        _stmt_stack[-1].append(value_1199)
                                        value_1200 = (value_1199._fields[2].get() if value_1199._addressed & (1 << 2) else value_1199._fields[2])
                                        _stmt_stack[-1].append(value_1200)
                                        if value_1200 is None:
                                            raise PortableFault(1, None)
                                        value_1201 = value_1200.get()
                                        _stmt_stack[-1].append(value_1201)
                                        value_1202 = len(value_1201.cells)
                                        value_1203 = int(value_1202) & ((1 << 64) - 1)
                                        value_1204 = value_1203 > 0
                                        if value_1204:
                                            def value_1205():
                                                nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14435_3a31a6d9b6_1124
                                                with _roots.heap.statement_context:
                                                    value_1206 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1206)
                                                    if value_1206 is None:
                                                        raise PortableFault(1, None)
                                                    value_1207 = value_1206.get()
                                                    _stmt_stack[-1].append(value_1207)
                                                    value_1208 = (value_1207._fields[2].get() if value_1207._addressed & (1 << 2) else value_1207._fields[2])
                                                    _stmt_stack[-1].append(value_1208)
                                                    value_1209 = local_t2p_l14398_1bd604ddda_4.get()
                                                    _stmt_stack[-1].append(value_1209)
                                                    if value_1209 is None:
                                                        raise PortableFault(1, None)
                                                    value_1210 = value_1209.get()
                                                    _stmt_stack[-1].append(value_1210)
                                                    value_1211 = (value_1210._fields[2].get() if value_1210._addressed & (1 << 2) else value_1210._fields[2])
                                                    _stmt_stack[-1].append(value_1211)
                                                    if value_1211 is None:
                                                        raise PortableFault(1, None)
                                                    value_1212 = value_1211.get()
                                                    _stmt_stack[-1].append(value_1212)
                                                    value_1213 = len(value_1212.cells)
                                                    value_1214 = int(value_1213) & ((1 << 64) - 1)
                                                    value_1215 = value_1214 - 1
                                                    value_1216 = int(value_1215) & ((1 << 64) - 1)
                                                    if value_1208 is None:
                                                        raise PortableFault(1, None)
                                                    value_1217 = value_1208.get()
                                                    _stmt_stack[-1].append(value_1217)
                                                    if value_1216 < 0 or value_1216 > len(value_1217.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1218 in value_1217.cells[value_1216:]:
                                                        value_1218.clear()
                                                    del value_1217.cells[value_1216:]
                                            value_1205()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_1219 = local_t2p_l14398_1bd604ddda_4.get()
                                                if value_1219 is None:
                                                    raise PortableFault(1, None)
                                                value_1220 = value_1219.get()
                                                value_1221 = (value_1220._fields[3].get() if value_1220._addressed & (1 << 3) else value_1220._fields[3])
                                                if value_1221 is None:
                                                    raise PortableFault(1, None)
                                                value_1222 = value_1221.get()
                                                value_1223 = len(value_1222.cells)
                                                value_1224 = int(value_1223) & ((1 << 64) - 1)
                                                value_1225 = float(value_1224)
                                                value_1226 = local_t2p_l14435_3a31a6d9b6_1124
                                                value_1227 = value_1225 > value_1226
                                                value_1228 = value_1227
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_1228:
                                                break
                                            try:
                                                def value_1229():
                                                    nonlocal local_t2p_l14402_15d2facd47_16, local_t2p_l14403_5283843297_20, local_t2p_l14404_5ea9018c5e_22, local_t2p_l14405_81629d957c_24, local_t2p_l14406_53aa94e71e_32, local_t2p_l14407_754972a211_44, local_t2p_l14408_c03f63b158_45, local_t2p_l14435_3a31a6d9b6_1124
                                                    try:
                                                        value_1230 = local_t2p_l14398_1bd604ddda_4.get()
                                                        if value_1230 is None:
                                                            raise PortableFault(1, None)
                                                        value_1231 = value_1230.get()
                                                        value_1232 = (value_1231._fields[3].get() if value_1231._addressed & (1 << 3) else value_1231._fields[3])
                                                        if value_1232 is None:
                                                            raise PortableFault(1, None)
                                                        value_1233 = value_1232.get()
                                                        value_1234 = local_t2p_l14398_1bd604ddda_4.get()
                                                        if value_1234 is None:
                                                            raise PortableFault(1, None)
                                                        value_1235 = value_1234.get()
                                                        value_1236 = (value_1235._fields[3].get() if value_1235._addressed & (1 << 3) else value_1235._fields[3])
                                                        if value_1236 is None:
                                                            raise PortableFault(1, None)
                                                        value_1237 = value_1236.get()
                                                        value_1238 = len(value_1237.cells)
                                                        value_1239 = int(value_1238) & ((1 << 64) - 1)
                                                        value_1240 = float(value_1239)
                                                        value_1241 = value_1240 - 1.0
                                                        value_1242 = value_1241
                                                        if math.isnan(value_1242):
                                                            value_1242 = 0
                                                        elif math.isinf(value_1242):
                                                            value_1242 = ((1 << 64) - 1) if value_1242 > 0 else 0
                                                        else:
                                                            value_1242 = int(value_1242)
                                                        value_1243 = int(value_1242) & ((1 << 64) - 1)
                                                        if value_1243 < 0 or value_1243 >= len(value_1233.cells):
                                                            raise PortableFault(1, None)
                                                        value_1244 = value_1233.cells[value_1243].get()
                                                        local_t2p_l14436_019ec57eeb_1244 = value_1244
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_1246 = local_t2p_l14398_1bd604ddda_4.get()
                                                        if value_1246 is None:
                                                            raise PortableFault(1, None)
                                                        value_1247 = value_1246.get()
                                                        value_1248 = (value_1247._fields[3].get() if value_1247._addressed & (1 << 3) else value_1247._fields[3])
                                                        if value_1248 is None:
                                                            raise PortableFault(1, None)
                                                        value_1249 = value_1248.get()
                                                        value_1250 = local_t2p_l14398_1bd604ddda_4.get()
                                                        if value_1250 is None:
                                                            raise PortableFault(1, None)
                                                        value_1251 = value_1250.get()
                                                        value_1252 = (value_1251._fields[3].get() if value_1251._addressed & (1 << 3) else value_1251._fields[3])
                                                        if value_1252 is None:
                                                            raise PortableFault(1, None)
                                                        value_1253 = value_1252.get()
                                                        value_1254 = len(value_1253.cells)
                                                        value_1255 = int(value_1254) & ((1 << 64) - 1)
                                                        value_1256 = float(value_1255)
                                                        value_1257 = value_1256 - 2.0
                                                        value_1258 = value_1257
                                                        if math.isnan(value_1258):
                                                            value_1258 = 0
                                                        elif math.isinf(value_1258):
                                                            value_1258 = ((1 << 64) - 1) if value_1258 > 0 else 0
                                                        else:
                                                            value_1258 = int(value_1258)
                                                        value_1259 = int(value_1258) & ((1 << 64) - 1)
                                                        if value_1259 < 0 or value_1259 >= len(value_1249.cells):
                                                            raise PortableFault(1, None)
                                                        value_1260 = value_1249.cells[value_1259].get()
                                                        local_t2p_l14437_256d1c2b88_1260 = value_1260
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_1262 = local_t2p_l14398_1bd604ddda_4.get()
                                                        _stmt_stack[-1].append(value_1262)
                                                        if value_1262 is None:
                                                            raise PortableFault(1, None)
                                                        value_1263 = value_1262.get()
                                                        _stmt_stack[-1].append(value_1263)
                                                        value_1264 = (value_1263._fields[3].get() if value_1263._addressed & (1 << 3) else value_1263._fields[3])
                                                        _stmt_stack[-1].append(value_1264)
                                                        if value_1264 is None:
                                                            raise PortableFault(1, None)
                                                        value_1265 = value_1264.get()
                                                        _stmt_stack[-1].append(value_1265)
                                                        value_1266 = len(value_1265.cells)
                                                        value_1267 = int(value_1266) & ((1 << 64) - 1)
                                                        value_1268 = value_1267 > 0
                                                        if value_1268:
                                                            with _roots.heap.statement_context:
                                                                value_1269 = local_t2p_l14398_1bd604ddda_4.get()
                                                                _stmt_stack[-1].append(value_1269)
                                                                if value_1269 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1270 = value_1269.get()
                                                                _stmt_stack[-1].append(value_1270)
                                                                value_1271 = (value_1270._fields[3].get() if value_1270._addressed & (1 << 3) else value_1270._fields[3])
                                                                _stmt_stack[-1].append(value_1271)
                                                                value_1272 = local_t2p_l14398_1bd604ddda_4.get()
                                                                _stmt_stack[-1].append(value_1272)
                                                                if value_1272 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1273 = value_1272.get()
                                                                _stmt_stack[-1].append(value_1273)
                                                                value_1274 = (value_1273._fields[3].get() if value_1273._addressed & (1 << 3) else value_1273._fields[3])
                                                                _stmt_stack[-1].append(value_1274)
                                                                if value_1274 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1275 = value_1274.get()
                                                                _stmt_stack[-1].append(value_1275)
                                                                value_1276 = len(value_1275.cells)
                                                                value_1277 = int(value_1276) & ((1 << 64) - 1)
                                                                value_1278 = value_1277 - 1
                                                                value_1279 = int(value_1278) & ((1 << 64) - 1)
                                                                if value_1271 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1280 = value_1271.get()
                                                                _stmt_stack[-1].append(value_1280)
                                                                if value_1279 < 0 or value_1279 > len(value_1280.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_1281 in value_1280.cells[value_1279:]:
                                                                    value_1281.clear()
                                                                del value_1280.cells[value_1279:]
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1282 = local_t2p_l14398_1bd604ddda_4.get()
                                                        _stmt_stack[-1].append(value_1282)
                                                        if value_1282 is None:
                                                            raise PortableFault(1, None)
                                                        value_1283 = value_1282.get()
                                                        _stmt_stack[-1].append(value_1283)
                                                        value_1284 = (value_1283._fields[3].get() if value_1283._addressed & (1 << 3) else value_1283._fields[3])
                                                        _stmt_stack[-1].append(value_1284)
                                                        if value_1284 is None:
                                                            raise PortableFault(1, None)
                                                        value_1285 = value_1284.get()
                                                        _stmt_stack[-1].append(value_1285)
                                                        value_1286 = len(value_1285.cells)
                                                        value_1287 = int(value_1286) & ((1 << 64) - 1)
                                                        value_1288 = value_1287 > 0
                                                        if value_1288:
                                                            with _roots.heap.statement_context:
                                                                value_1289 = local_t2p_l14398_1bd604ddda_4.get()
                                                                _stmt_stack[-1].append(value_1289)
                                                                if value_1289 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1290 = value_1289.get()
                                                                _stmt_stack[-1].append(value_1290)
                                                                value_1291 = (value_1290._fields[3].get() if value_1290._addressed & (1 << 3) else value_1290._fields[3])
                                                                _stmt_stack[-1].append(value_1291)
                                                                value_1292 = local_t2p_l14398_1bd604ddda_4.get()
                                                                _stmt_stack[-1].append(value_1292)
                                                                if value_1292 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1293 = value_1292.get()
                                                                _stmt_stack[-1].append(value_1293)
                                                                value_1294 = (value_1293._fields[3].get() if value_1293._addressed & (1 << 3) else value_1293._fields[3])
                                                                _stmt_stack[-1].append(value_1294)
                                                                if value_1294 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1295 = value_1294.get()
                                                                _stmt_stack[-1].append(value_1295)
                                                                value_1296 = len(value_1295.cells)
                                                                value_1297 = int(value_1296) & ((1 << 64) - 1)
                                                                value_1298 = value_1297 - 1
                                                                value_1299 = int(value_1298) & ((1 << 64) - 1)
                                                                if value_1291 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1300 = value_1291.get()
                                                                _stmt_stack[-1].append(value_1300)
                                                                if value_1299 < 0 or value_1299 > len(value_1300.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_1301 in value_1300.cells[value_1299:]:
                                                                    value_1301.clear()
                                                                del value_1300.cells[value_1299:]
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1302 = local_t2p_l14437_256d1c2b88_1260
                                                        value_1303 = local_t2p_l14398_1bd604ddda_4.get()
                                                        _stmt_stack[-1].append(value_1303)
                                                        if value_1303 is None:
                                                            raise PortableFault(1, None)
                                                        value_1304 = value_1303.get()
                                                        _stmt_stack[-1].append(value_1304)
                                                        value_1305 = (value_1304._fields[0].get() if value_1304._addressed & (1 << 0) else value_1304._fields[0])
                                                        _stmt_stack[-1].append(value_1305)
                                                        if value_1305 is None:
                                                            raise PortableFault(1, None)
                                                        value_1306 = value_1305.get()
                                                        _stmt_stack[-1].append(value_1306)
                                                        value_1307 = len(value_1306.cells)
                                                        value_1308 = int(value_1307) & ((1 << 64) - 1)
                                                        value_1309 = float(value_1308)
                                                        value_1310 = value_1302 < value_1309
                                                        if value_1310:
                                                            try:
                                                                value_1311 = None
                                                                try:
                                                                    value_1313 = local_t2p_l14398_1bd604ddda_4.get()
                                                                    if value_1313 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1314 = value_1313.get()
                                                                    value_1315 = (value_1314._fields[0].get() if value_1314._addressed & (1 << 0) else value_1314._fields[0])
                                                                    if value_1315 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1316 = value_1315.get()
                                                                    value_1312 = value_1316
                                                                except PortableFault as value_1317:
                                                                    value_1311 = value_1317
                                                                    value_1312 = None
                                                                value_1318 = local_t2p_l14437_256d1c2b88_1260
                                                                value_1319 = value_1318
                                                                if math.isnan(value_1319):
                                                                    value_1319 = 0
                                                                elif math.isinf(value_1319):
                                                                    value_1319 = ((1 << 64) - 1) if value_1319 > 0 else 0
                                                                else:
                                                                    value_1319 = int(value_1319)
                                                                value_1320 = int(value_1319) & ((1 << 64) - 1)
                                                                value_1321 = local_t2p_l14436_019ec57eeb_1244
                                                                if value_1311 is not None:
                                                                    raise value_1311
                                                                if value_1320 < 0 or value_1320 >= len(value_1312.cells):
                                                                    raise PortableFault(1, None)
                                                                value_1312.cells[value_1320].value = value_1321
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            try:
                                                                value_1322 = None
                                                                try:
                                                                    value_1324 = local_t2p_l14398_1bd604ddda_4.get()
                                                                    if value_1324 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1325 = value_1324.get()
                                                                    value_1326 = (value_1325._fields[1].get() if value_1325._addressed & (1 << 1) else value_1325._fields[1])
                                                                    if value_1326 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1327 = value_1326.get()
                                                                    value_1323 = value_1327
                                                                except PortableFault as value_1328:
                                                                    value_1322 = value_1328
                                                                    value_1323 = None
                                                                value_1329 = local_t2p_l14437_256d1c2b88_1260
                                                                value_1330 = local_t2p_l14398_1bd604ddda_4.get()
                                                                if value_1330 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1331 = value_1330.get()
                                                                value_1332 = (value_1331._fields[0].get() if value_1331._addressed & (1 << 0) else value_1331._fields[0])
                                                                if value_1332 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1333 = value_1332.get()
                                                                value_1334 = len(value_1333.cells)
                                                                value_1335 = int(value_1334) & ((1 << 64) - 1)
                                                                value_1336 = float(value_1335)
                                                                value_1337 = value_1329 - value_1336
                                                                value_1338 = value_1337
                                                                if math.isnan(value_1338):
                                                                    value_1338 = 0
                                                                elif math.isinf(value_1338):
                                                                    value_1338 = ((1 << 64) - 1) if value_1338 > 0 else 0
                                                                else:
                                                                    value_1338 = int(value_1338)
                                                                value_1339 = int(value_1338) & ((1 << 64) - 1)
                                                                value_1340 = local_t2p_l14436_019ec57eeb_1244
                                                                if value_1322 is not None:
                                                                    raise value_1322
                                                                if value_1339 < 0 or value_1339 >= len(value_1323.cells):
                                                                    raise PortableFault(1, None)
                                                                value_1323.cells[value_1339].value = value_1340
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                value_1229()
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

_linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4 = False
def fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4(state, local_t2p_l14540_e5bf87ba37_0, local_t2p_l14541_35cf5f097d_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4"
    global _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4, unit_51fda80c043a, unit_978244ecfe9e, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4 = True
    with state._heap.frame(state, (local_t2p_l14540_e5bf87ba37_0, local_t2p_l14541_35cf5f097d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14540_e5bf87ba37_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_5, value_6)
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
                value_8 = local_t2p_l14540_e5bf87ba37_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14541_35cf5f097d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, value_10, value_17)
                _stmt_stack[-1].append(value_18)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6 = False
def fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, local_t2p_l14615_3459883d9f_0, local_t2p_l14616_ea259a3166_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_ea7d341df42a, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6 = True
    with state._heap.frame(state, (local_t2p_l14615_3459883d9f_0, local_t2p_l14616_ea259a3166_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14616_ea259a3166_1.get()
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
                    value_10 = local_t2p_l14616_ea259a3166_1.get()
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
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
                local_t2p_l14617_2bb77a5924_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14616_ea259a3166_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 > 1.0
                if value_25:
                    value_27 = local_t2p_l14616_ea259a3166_1.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = 1.0
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_30 < 0 or value_30 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_31 = value_28.cells[value_30].get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_26 = value_32
                else:
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_33)
                    value_26 = value_33
                local_t2p_l14618_71ba16019c_33 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l14618_71ba16019c_33.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_37)
                local_t2p_l14619_d594b98fe7_38 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_40 = _Vector([], 0)
                        local_t2p_l14620_3f64ae9efe_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l14620_3f64ae9efe_40)
                    value_43 = value_42
                local_t2p_l14621_bedf9e02cf_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l14619_d594b98fe7_38
                value_46 = not (value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l14618_71ba16019c_33.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_49)
                                value_51 = value_50.encode('utf-16-le')
                                def value_52(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_53 = _roots.keep(value_52(value_51))
                                local_t2p_l14622_1cace2a5b5_53 = _roots.bind(_Cell(value_53))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l14622_1cace2a5b5_53)
                            value_56 = value_55
                        local_t2p_l14621_bedf9e02cf_43.value = value_56
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l14615_3459883d9f_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("global")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62)
                local_t2p_l14623_24c0132198_63 = value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l14623_24c0132198_63
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l14615_3459883d9f_0.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _storage._copy_722c8d56560652(value_67, False)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell("unicode")
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72)
                    value_74 = value_73
                    if not value_73:
                        value_75 = local_t2p_l14615_3459883d9f_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("unicodeSets")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80)
                        value_74 = value_81
                    value_66 = value_74
                local_t2p_l14624_c80c95994b_81 = value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_83 = local_t2p_l14617_2bb77a5924_18
                        value_84 = value_83.encode('utf-16-le')
                        def value_85(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_86 = value_85(value_84)
                        local_t2p_l14625_89d9f1a102_86 = _roots.bind(_Cell(value_86))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l14625_89d9f1a102_86)
                    value_89 = value_88
                local_t2p_l14626_e3e181570a_89 = _roots.bind(_Cell(value_89))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l14623_24c0132198_63
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l14615_3459883d9f_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_95)
                        value_96 = 0.0
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_94, value_95, value_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = _Vector([], 0)
                        local_t2p_l14627_fe8c27842a_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l14627_fe8c27842a_100)
                    value_103 = value_102
                local_t2p_l14628_7f8c164553_103 = value_103
                _roots.scopes[-1].append(local_t2p_l14628_7f8c164553_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    while True:
                        try:
                            value_105 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_105:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l14615_3459883d9f_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _storage._copy_722c8d56560652(value_106, False)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l14617_2bb77a5924_18
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_108, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l14629_f3a3291563_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l14629_f3a3291563_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l14629_f3a3291563_111
                                    value_114 = _storage._read_tag_722c8d56560652(value_113, _roots.operands[-1])
                                    value_115 = value_114 == 1
                                    if value_115:
                                        def value_116():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_116()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l14628_7f8c164553_103
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l14629_f3a3291563_111
                                    value_120 = _storage._copy_722c8d56560652(value_119, False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = value_118.capacity
                                    try:
                                        value_118.cells.append(_Cell(value_120))
                                        value_122 = len(value_118.cells)
                                        value_118.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                        if value_118.capacity != value_121:
                                            value_118.owner = object()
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
                                    value_123 = local_t2p_l14623_24c0132198_63
                                    value_124 = not (value_123)
                                    if value_124:
                                        def value_125():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_125()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l14629_f3a3291563_111
                                    value_127 = _storage._copy_722c8d56560652(value_126, False)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_128)
                                    value_130 = value_129 == ""
                                    if value_130:
                                        def value_131():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81
                                            with _roots.heap.statement_context:
                                                value_132 = local_t2p_l14615_3459883d9f_0.get()
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = local_t2p_l14626_e3e181570a_89.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = local_t2p_l14615_3459883d9f_0.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _storage._copy_722c8d56560652(value_138, False)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_143)
                                                value_145 = _Cell(value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = local_t2p_l14624_c80c95994b_81
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_137, value_145, value_147)
                                                value_149 = value_148
                                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_134, value_135, value_151)
                                        value_131()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_153 = _Vector([], 0)
                        local_t2p_l14630_f48be5d860_153 = _roots.bind(_Cell(value_153))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_155 = _roots.keep(local_t2p_l14630_f48be5d860_153)
                    value_156 = value_155
                local_t2p_l14631_d4ebdd3940_156 = _roots.bind(_Cell(value_156))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14632_82ed51ca5c_157 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14633_b3415a311a_158 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_160 = local_t2p_l14633_b3415a311a_158
                            value_161 = local_t2p_l14628_7f8c164553_103
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            value_163 = len(value_162.cells)
                            value_164 = int(value_163) & ((1 << 64) - 1)
                            value_165 = float(value_164)
                            value_166 = value_160 < value_165
                            value_167 = value_166
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_167:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_168 = local_t2p_l14628_7f8c164553_103
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    value_170 = local_t2p_l14633_b3415a311a_158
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
                                    value_174 = _storage._copy_722c8d56560652(value_173, False)
                                    local_t2p_l14634_1eaf281ef6_174 = _roots.bind(_Cell(value_174))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_176 = local_t2p_l14634_1eaf281ef6_174.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _storage._copy_722c8d56560652(value_176, False)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("length")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_181)
                                    local_t2p_l14635_a1d94cdd76_182 = value_182
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_184 = local_t2p_l14634_1eaf281ef6_174.get()
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _storage._copy_722c8d56560652(value_184, False)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = _Cell(value_185)
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_186)
                                            value_188 = value_187.encode('utf-16-le')
                                            def value_189(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_190 = _roots.keep(value_189(value_188))
                                            local_t2p_l14636_33f016f5e8_190 = _roots.bind(_Cell(value_190))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_192 = _roots.keep(local_t2p_l14636_33f016f5e8_190)
                                        value_193 = value_192
                                    local_t2p_l14637_605c7e901b_193 = _roots.bind(_Cell(value_193))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l14634_1eaf281ef6_174.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _storage._copy_722c8d56560652(value_195, False)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("index")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_197, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_200)
                                    local_t2p_l14638_8913f33c8d_201 = value_201
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_203 = local_t2p_l14638_8913f33c8d_201
                                    value_204 = value_203 < 0.0
                                    if value_204:
                                        def value_205():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201
                                            try:
                                                local_t2p_l14638_8913f33c8d_201 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_205()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_206 = local_t2p_l14638_8913f33c8d_201
                                    value_207 = local_t2p_l14626_e3e181570a_89.get()
                                    _stmt_stack[-1].append(value_207)
                                    if value_207 is None:
                                        raise PortableFault(1, None)
                                    value_208 = value_207.get()
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = len(value_208.cells)
                                    value_210 = int(value_209) & ((1 << 64) - 1)
                                    value_211 = float(value_210)
                                    value_212 = value_206 > value_211
                                    if value_212:
                                        def value_213():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201
                                            try:
                                                value_214 = local_t2p_l14626_e3e181570a_89.get()
                                                if value_214 is None:
                                                    raise PortableFault(1, None)
                                                value_215 = value_214.get()
                                                value_216 = len(value_215.cells)
                                                value_217 = int(value_216) & ((1 << 64) - 1)
                                                value_218 = float(value_217)
                                                local_t2p_l14638_8913f33c8d_201 = value_218
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_213()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_219 = _Vector([], 0)
                                            local_t2p_l14639_33ca743bd5_219 = _roots.bind(_Cell(value_219))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_221 = _roots.keep(local_t2p_l14639_33ca743bd5_219)
                                        value_222 = value_221
                                    local_t2p_l14640_963381520f_222 = _roots.bind(_Cell(value_222))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l14641_a50fd958d0_223 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_225 = local_t2p_l14641_a50fd958d0_223
                                                value_226 = local_t2p_l14635_a1d94cdd76_182
                                                value_227 = value_225 < value_226
                                                value_228 = value_227
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_228:
                                                break
                                            try:
                                                def value_229():
                                                    nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201, local_t2p_l14641_a50fd958d0_223
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_230 = local_t2p_l14634_1eaf281ef6_174.get()
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = _storage._copy_722c8d56560652(value_230, False)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_233 = local_t2p_l14641_a50fd958d0_223
                                                                    local_t2p_l14642_7c8d3ddc08_233 = value_233
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_235 = local_t2p_l14642_7c8d3ddc08_233
                                                                value_236 = value_235 == 0.0
                                                                if value_236:
                                                                    value_237 = "0"
                                                                else:
                                                                    value_238 = local_t2p_l14642_7c8d3ddc08_233
                                                                    value_239 = _roots.keep(_t2p_float_text(value_238, 64, "Decimal"))
                                                                    value_237 = value_239
                                                                value_240 = _roots.keep(value_237)
                                                            value_241 = value_240 + ""
                                                            value_242 = "" + value_241
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_232, value_243)
                                                            _stmt_stack[-1].append(value_244)
                                                            local_t2p_l14643_0c66360517_244 = value_244
                                                            _roots.scopes[-1].append(local_t2p_l14643_0c66360517_244)
                                                        with _roots.heap.statement_context:
                                                            value_246 = local_t2p_l14640_963381520f_222.get()
                                                            _stmt_stack[-1].append(value_246)
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            _stmt_stack[-1].append(value_247)
                                                            value_248 = local_t2p_l14643_0c66360517_244
                                                            value_249 = _storage._read_tag_722c8d56560652(value_248, _roots.operands[-1])
                                                            value_250 = value_249 == 0
                                                            if value_250:
                                                                value_252 = local_t2p_l14643_0c66360517_244
                                                                value_253 = _storage._copy_722c8d56560652(value_252, False)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_251 = value_253
                                                            else:
                                                                value_254 = local_t2p_l14643_0c66360517_244
                                                                value_255 = _storage._copy_722c8d56560652(value_254, False)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_256)
                                                                value_258 = value_257
                                                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                                                _stmt_stack[-1].append(value_259)
                                                                value_251 = value_259
                                                            value_260 = value_247.capacity
                                                            try:
                                                                value_247.cells.append(_Cell(value_251))
                                                                value_261 = len(value_247.cells)
                                                                value_247.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                                                                if value_247.capacity != value_260:
                                                                    value_247.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_229()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_262():
                                                    nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201, local_t2p_l14641_a50fd958d0_223
                                                    try:
                                                        value_263 = local_t2p_l14641_a50fd958d0_223
                                                        value_264 = value_263 + 1.0
                                                        local_t2p_l14641_a50fd958d0_223 = value_264
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_262()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_265 = local_t2p_l14634_1eaf281ef6_174.get()
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _storage._copy_722c8d56560652(value_265, False)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell("groups")
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_267, value_268)
                                    _stmt_stack[-1].append(value_269)
                                    local_t2p_l14644_fb977c90e2_269 = _roots.bind(_Cell(value_269))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_271 = _Vector([], 0)
                                            local_t2p_l14645_ccdfbd5a17_271 = _roots.bind(_Cell(value_271))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_273 = _roots.keep(local_t2p_l14645_ccdfbd5a17_271)
                                        value_274 = value_273
                                    local_t2p_l14646_512e94308d_274 = _roots.bind(_Cell(value_274))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_276 = local_t2p_l14619_d594b98fe7_38
                                    if value_276:
                                        def value_277():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_278 = local_t2p_l14637_605c7e901b_193.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            if value_278 is None:
                                                                raise PortableFault(1, None)
                                                            value_279 = value_278.get()
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = 0.0
                                                            if math.isnan(value_280):
                                                                value_280 = 0
                                                            elif math.isinf(value_280):
                                                                value_280 = ((1 << 64) - 1) if value_280 > 0 else 0
                                                            else:
                                                                value_280 = int(value_280)
                                                            value_281 = int(value_280) & ((1 << 64) - 1)
                                                            value_282 = local_t2p_l14637_605c7e901b_193.get()
                                                            _stmt_stack[-1].append(value_282)
                                                            if value_282 is None:
                                                                raise PortableFault(1, None)
                                                            value_283 = value_282.get()
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = len(value_283.cells)
                                                            value_285 = int(value_284) & ((1 << 64) - 1)
                                                            value_286 = float(value_285)
                                                            value_287 = value_286
                                                            if math.isnan(value_287):
                                                                value_287 = 0
                                                            elif math.isinf(value_287):
                                                                value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                                                            else:
                                                                value_287 = int(value_287)
                                                            value_288 = int(value_287) & ((1 << 64) - 1)
                                                            if value_281 < 0 or value_288 < value_281 or value_288 > len(value_279.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_289 = _roots.keep(bytearray())
                                                            for value_290 in range(value_281, value_288):
                                                                value_291 = _roots.keep(value_279.cells[value_290].get())
                                                                if not (0 <= value_291 <= 65535) or int(value_291) != value_291:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_292 = int(value_291)
                                                                value_289.append(value_292 & 255)
                                                                value_289.append(value_292 >> 8)
                                                            try:
                                                                value_293 = value_289.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_294 = value_293
                                                            value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = _roots.keep(_Vector([value_296], 1))
                                                            local_t2p_l14647_5427331897_297 = _roots.bind(_Cell(value_297))
                                                        value_299 = _roots.keep(local_t2p_l14647_5427331897_297)
                                                        value_300 = value_299
                                                    local_t2p_l14648_2c18fa4b0a_300 = value_300
                                                    _roots.scopes[-1].append(local_t2p_l14648_2c18fa4b0a_300)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l14649_53f97fa712_301 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_303 = local_t2p_l14649_53f97fa712_301
                                                                value_304 = local_t2p_l14640_963381520f_222.get()
                                                                if value_304 is None:
                                                                    raise PortableFault(1, None)
                                                                value_305 = value_304.get()
                                                                value_306 = len(value_305.cells)
                                                                value_307 = int(value_306) & ((1 << 64) - 1)
                                                                value_308 = float(value_307)
                                                                value_309 = value_303 < value_308
                                                                value_310 = value_309
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_310:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_311 = local_t2p_l14648_2c18fa4b0a_300
                                                                    if value_311 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_312 = value_311.get()
                                                                    _stmt_stack[-1].append(value_312)
                                                                    value_313 = local_t2p_l14640_963381520f_222.get()
                                                                    _stmt_stack[-1].append(value_313)
                                                                    if value_313 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_314 = value_313.get()
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = local_t2p_l14649_53f97fa712_301
                                                                    value_316 = value_315
                                                                    if math.isnan(value_316):
                                                                        value_316 = 0
                                                                    elif math.isinf(value_316):
                                                                        value_316 = ((1 << 64) - 1) if value_316 > 0 else 0
                                                                    else:
                                                                        value_316 = int(value_316)
                                                                    value_317 = int(value_316) & ((1 << 64) - 1)
                                                                    if value_317 < 0 or value_317 >= len(value_314.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_318 = value_314.cells[value_317].get()
                                                                    _stmt_stack[-1].append(value_318)
                                                                    value_319 = _storage._copy_722c8d56560652(value_318, False)
                                                                    _stmt_stack[-1].append(value_319)
                                                                    value_320 = value_312.capacity
                                                                    try:
                                                                        value_312.cells.append(_Cell(value_319))
                                                                        value_321 = len(value_312.cells)
                                                                        value_312.capacity = value_320 if value_321 <= value_320 else max(value_321, max(1, value_320 * 2))
                                                                        if value_312.capacity != value_320:
                                                                            value_312.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_322 = local_t2p_l14649_53f97fa712_301
                                                                    value_323 = value_322 + 1.0
                                                                    local_t2p_l14649_53f97fa712_301 = value_323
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
                                                    value_324 = local_t2p_l14648_2c18fa4b0a_300
                                                    if value_324 is None:
                                                        raise PortableFault(1, None)
                                                    value_325 = value_324.get()
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = local_t2p_l14638_8913f33c8d_201
                                                    value_327 = value_326
                                                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_327,))
                                                    _stmt_stack[-1].append(value_328)
                                                    value_329 = value_325.capacity
                                                    try:
                                                        value_325.cells.append(_Cell(value_328))
                                                        value_330 = len(value_325.cells)
                                                        value_325.capacity = value_329 if value_330 <= value_329 else max(value_330, max(1, value_329 * 2))
                                                        if value_325.capacity != value_329:
                                                            value_325.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_331 = local_t2p_l14648_2c18fa4b0a_300
                                                    if value_331 is None:
                                                        raise PortableFault(1, None)
                                                    value_332 = value_331.get()
                                                    _stmt_stack[-1].append(value_332)
                                                    value_333 = local_t2p_l14617_2bb77a5924_18
                                                    value_334 = value_333
                                                    value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                                    _stmt_stack[-1].append(value_335)
                                                    value_336 = value_332.capacity
                                                    try:
                                                        value_332.cells.append(_Cell(value_335))
                                                        value_337 = len(value_332.cells)
                                                        value_332.capacity = value_336 if value_337 <= value_336 else max(value_337, max(1, value_336 * 2))
                                                        if value_332.capacity != value_336:
                                                            value_332.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l14644_fb977c90e2_269.get()
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = _storage._read_tag_722c8d56560652(value_338, _roots.operands[-1])
                                                    value_340 = value_339 != 0
                                                    if value_340:
                                                        with _roots.heap.statement_context:
                                                            value_341 = local_t2p_l14648_2c18fa4b0a_300
                                                            if value_341 is None:
                                                                raise PortableFault(1, None)
                                                            value_342 = value_341.get()
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l14644_fb977c90e2_269.get()
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = _storage._copy_722c8d56560652(value_343, False)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = value_342.capacity
                                                            try:
                                                                value_342.cells.append(_Cell(value_344))
                                                                value_346 = len(value_342.cells)
                                                                value_342.capacity = value_345 if value_346 <= value_345 else max(value_346, max(1, value_345 * 2))
                                                                if value_342.capacity != value_345:
                                                                    value_342.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_347 = local_t2p_l14646_512e94308d_274.get()
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = _Cell(value_347)
                                                    _stmt_stack[-1].append(value_348)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_349 = local_t2p_l14618_71ba16019c_33.get()
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = _storage._copy_722c8d56560652(value_349, False)
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = _Cell(value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = local_t2p_l14648_2c18fa4b0a_300
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_351, value_353, value_355)
                                                            _stmt_stack[-1].append(value_356)
                                                            value_357 = _Cell(value_356)
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_357)
                                                            value_359 = value_358.encode('utf-16-le')
                                                            def value_360(raw):
                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                            value_361 = _roots.keep(value_360(value_359))
                                                            local_t2p_l14650_f6393a6f05_361 = _roots.bind(_Cell(value_361))
                                                        value_363 = _roots.keep(local_t2p_l14650_f6393a6f05_361)
                                                        value_364 = value_363
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_348, value_365)
                                        value_277()
                                    else:
                                        def value_367():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201
                                            with _roots.heap.statement_context:
                                                value_368 = local_t2p_l14644_fb977c90e2_269.get()
                                                _stmt_stack[-1].append(value_368)
                                                value_369 = _storage._read_tag_722c8d56560652(value_368, _roots.operands[-1])
                                                value_370 = value_369 == 1
                                                if value_370:
                                                    with _roots.heap.statement_context:
                                                        value_371 = _Cell("Cannot convert undefined or null to object")
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_373 = local_t2p_l14637_605c7e901b_193.get()
                                                _stmt_stack[-1].append(value_373)
                                                value_374 = _Cell(value_373)
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = local_t2p_l14626_e3e181570a_89.get()
                                                _stmt_stack[-1].append(value_375)
                                                value_376 = _Cell(value_375)
                                                _stmt_stack[-1].append(value_376)
                                                value_377 = local_t2p_l14638_8913f33c8d_201
                                                value_378 = _Cell(value_377)
                                                _stmt_stack[-1].append(value_378)
                                                value_379 = local_t2p_l14640_963381520f_222.get()
                                                _stmt_stack[-1].append(value_379)
                                                value_380 = _Cell(value_379)
                                                _stmt_stack[-1].append(value_380)
                                                value_381 = local_t2p_l14644_fb977c90e2_269.get()
                                                _stmt_stack[-1].append(value_381)
                                                value_382 = _storage._copy_722c8d56560652(value_381, False)
                                                _stmt_stack[-1].append(value_382)
                                                value_383 = _Cell(value_382)
                                                _stmt_stack[-1].append(value_383)
                                                value_384 = local_t2p_l14621_bedf9e02cf_43.get()
                                                _stmt_stack[-1].append(value_384)
                                                value_385 = _Cell(value_384)
                                                _stmt_stack[-1].append(value_385)
                                                value_386 = local_t2p_l14646_512e94308d_274.get()
                                                _stmt_stack[-1].append(value_386)
                                                value_387 = _Cell(value_386)
                                                _stmt_stack[-1].append(value_387)
                                                value_388 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2(state, value_374, value_376, value_378, value_380, value_383, value_385, value_387)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_367()
                                with _roots.heap.statement_context:
                                    value_389 = local_t2p_l14638_8913f33c8d_201
                                    value_390 = local_t2p_l14632_82ed51ca5c_157
                                    value_391 = value_389 >= value_390
                                    if value_391:
                                        def value_392():
                                            nonlocal local_t2p_l14617_2bb77a5924_18, local_t2p_l14619_d594b98fe7_38, local_t2p_l14623_24c0132198_63, local_t2p_l14624_c80c95994b_81, local_t2p_l14632_82ed51ca5c_157, local_t2p_l14633_b3415a311a_158, local_t2p_l14635_a1d94cdd76_182, local_t2p_l14638_8913f33c8d_201
                                            with _roots.heap.statement_context:
                                                try:
                                                    value_393 = local_t2p_l14632_82ed51ca5c_157
                                                    local_t2p_l14651_2bd258a2d3_393 = value_393
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_395 = local_t2p_l14651_2bd258a2d3_393
                                                            value_396 = local_t2p_l14638_8913f33c8d_201
                                                            value_397 = value_395 < value_396
                                                            value_398 = value_397
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_398:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_399 = local_t2p_l14631_d4ebdd3940_156.get()
                                                                _stmt_stack[-1].append(value_399)
                                                                if value_399 is None:
                                                                    raise PortableFault(1, None)
                                                                value_400 = value_399.get()
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = local_t2p_l14626_e3e181570a_89.get()
                                                                _stmt_stack[-1].append(value_401)
                                                                if value_401 is None:
                                                                    raise PortableFault(1, None)
                                                                value_402 = value_401.get()
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = local_t2p_l14651_2bd258a2d3_393
                                                                value_404 = value_403
                                                                if math.isnan(value_404):
                                                                    value_404 = 0
                                                                elif math.isinf(value_404):
                                                                    value_404 = ((1 << 64) - 1) if value_404 > 0 else 0
                                                                else:
                                                                    value_404 = int(value_404)
                                                                value_405 = int(value_404) & ((1 << 64) - 1)
                                                                if value_405 < 0 or value_405 >= len(value_402.cells):
                                                                    raise PortableFault(1, None)
                                                                value_406 = value_402.cells[value_405].get()
                                                                value_407 = value_400.capacity
                                                                try:
                                                                    value_400.cells.append(_Cell(value_406))
                                                                    value_408 = len(value_400.cells)
                                                                    value_400.capacity = value_407 if value_408 <= value_407 else max(value_408, max(1, value_407 * 2))
                                                                    if value_400.capacity != value_407:
                                                                        value_400.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_409 = local_t2p_l14651_2bd258a2d3_393
                                                                value_410 = value_409 + 1.0
                                                                local_t2p_l14651_2bd258a2d3_393 = value_410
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
                                                value_411 = local_t2p_l14631_d4ebdd3940_156.get()
                                                _stmt_stack[-1].append(value_411)
                                                value_412 = _Cell(value_411)
                                                _stmt_stack[-1].append(value_412)
                                                value_413 = local_t2p_l14646_512e94308d_274.get()
                                                _stmt_stack[-1].append(value_413)
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_412, value_414)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_416 = local_t2p_l14638_8913f33c8d_201
                                                value_417 = local_t2p_l14637_605c7e901b_193.get()
                                                if value_417 is None:
                                                    raise PortableFault(1, None)
                                                value_418 = value_417.get()
                                                value_419 = len(value_418.cells)
                                                value_420 = int(value_419) & ((1 << 64) - 1)
                                                value_421 = float(value_420)
                                                value_422 = value_416 + value_421
                                                local_t2p_l14632_82ed51ca5c_157 = value_422
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_392()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_423 = local_t2p_l14633_b3415a311a_158
                                value_424 = value_423 + 1.0
                                local_t2p_l14633_b3415a311a_158 = value_424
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
                try:
                    value_425 = local_t2p_l14632_82ed51ca5c_157
                    local_t2p_l14652_634de988e1_425 = value_425
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_427 = local_t2p_l14652_634de988e1_425
                            value_428 = local_t2p_l14626_e3e181570a_89.get()
                            if value_428 is None:
                                raise PortableFault(1, None)
                            value_429 = value_428.get()
                            value_430 = len(value_429.cells)
                            value_431 = int(value_430) & ((1 << 64) - 1)
                            value_432 = float(value_431)
                            value_433 = value_427 < value_432
                            value_434 = value_433
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_434:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_435 = local_t2p_l14631_d4ebdd3940_156.get()
                                _stmt_stack[-1].append(value_435)
                                if value_435 is None:
                                    raise PortableFault(1, None)
                                value_436 = value_435.get()
                                _stmt_stack[-1].append(value_436)
                                value_437 = local_t2p_l14626_e3e181570a_89.get()
                                _stmt_stack[-1].append(value_437)
                                if value_437 is None:
                                    raise PortableFault(1, None)
                                value_438 = value_437.get()
                                _stmt_stack[-1].append(value_438)
                                value_439 = local_t2p_l14652_634de988e1_425
                                value_440 = value_439
                                if math.isnan(value_440):
                                    value_440 = 0
                                elif math.isinf(value_440):
                                    value_440 = ((1 << 64) - 1) if value_440 > 0 else 0
                                else:
                                    value_440 = int(value_440)
                                value_441 = int(value_440) & ((1 << 64) - 1)
                                if value_441 < 0 or value_441 >= len(value_438.cells):
                                    raise PortableFault(1, None)
                                value_442 = value_438.cells[value_441].get()
                                value_443 = value_436.capacity
                                try:
                                    value_436.cells.append(_Cell(value_442))
                                    value_444 = len(value_436.cells)
                                    value_436.capacity = value_443 if value_444 <= value_443 else max(value_444, max(1, value_443 * 2))
                                    if value_436.capacity != value_443:
                                        value_436.owner = object()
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
                                value_445 = local_t2p_l14652_634de988e1_425
                                value_446 = value_445 + 1.0
                                local_t2p_l14652_634de988e1_425 = value_446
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
                value_447 = local_t2p_l14631_d4ebdd3940_156.get()
                _stmt_stack[-1].append(value_447)
                if value_447 is None:
                    raise PortableFault(1, None)
                value_448 = value_447.get()
                _stmt_stack[-1].append(value_448)
                value_449 = 0.0
                if math.isnan(value_449):
                    value_449 = 0
                elif math.isinf(value_449):
                    value_449 = ((1 << 64) - 1) if value_449 > 0 else 0
                else:
                    value_449 = int(value_449)
                value_450 = int(value_449) & ((1 << 64) - 1)
                value_451 = local_t2p_l14631_d4ebdd3940_156.get()
                _stmt_stack[-1].append(value_451)
                if value_451 is None:
                    raise PortableFault(1, None)
                value_452 = value_451.get()
                _stmt_stack[-1].append(value_452)
                value_453 = len(value_452.cells)
                value_454 = int(value_453) & ((1 << 64) - 1)
                value_455 = float(value_454)
                value_456 = value_455
                if math.isnan(value_456):
                    value_456 = 0
                elif math.isinf(value_456):
                    value_456 = ((1 << 64) - 1) if value_456 > 0 else 0
                else:
                    value_456 = int(value_456)
                value_457 = int(value_456) & ((1 << 64) - 1)
                if value_450 < 0 or value_457 < value_450 or value_457 > len(value_448.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_458 = _roots.keep(bytearray())
                for value_459 in range(value_450, value_457):
                    value_460 = _roots.keep(value_448.cells[value_459].get())
                    if not (0 <= value_460 <= 65535) or int(value_460) != value_460:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_461 = int(value_460)
                    value_458.append(value_461 & 255)
                    value_458.append(value_461 >> 8)
                try:
                    value_462 = value_458.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_463 = value_462
                value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                _stmt_stack[-1].append(value_464)
                _roots.operands[0].append(value_464)
                return value_464
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7 = False
def fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7(state, local_t2p_l14694_0c335258a1_0, local_t2p_l14695_1c649ff19a_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7"
    global _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7, unit_5229676a188f, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7 = True
    with state._heap.frame(state, (local_t2p_l14694_0c335258a1_0, local_t2p_l14695_1c649ff19a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14695_1c649ff19a_1.get()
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
                    value_10 = local_t2p_l14695_1c649ff19a_1.get()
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
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                local_t2p_l14696_11ebbcbcec_16 = value_9
                _roots.scopes[-1].append(local_t2p_l14696_11ebbcbcec_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l14696_11ebbcbcec_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_20)
                local_t2p_l14697_676c300248_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l14697_676c300248_21
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l14695_1c649ff19a_1.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_29 < 2.0
                    value_31 = value_30
                    if not value_30:
                        value_32 = local_t2p_l14695_1c649ff19a_1.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 1.0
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
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                        value_38 = value_37 == 0
                        value_31 = value_38
                    value_24 = value_31
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l14696_11ebbcbcec_16
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("constructor")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_5229676a188f.fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _storage._equal_722c8d56560652(value_43, value_44)
                        if value_45:
                            try:
                                value_46 = local_t2p_l14696_11ebbcbcec_16
                                value_47 = _storage._copy_722c8d56560652(value_46, False)
                                _roots.operands[0].append(value_47)
                                return value_47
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
                value_48 = local_t2p_l14695_1c649ff19a_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l14697_676c300248_21
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_efc399a19347.fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb(state, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825 = False
def fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00 = False
def fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0381eb002c = True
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

def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c6c2702920(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c6c2702920"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_593c98af58 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1(state)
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
