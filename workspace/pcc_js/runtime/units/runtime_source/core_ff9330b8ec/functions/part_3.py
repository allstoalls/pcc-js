# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965 = False
def fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965"
    global _linked_fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e = False
def fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
    global _linked_fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e = True
    try:
        value_3 = local_t2p_l148_6d4368a803_0
        value_4 = local_t2p_l149_a3697c3e83_1
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_3, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e = False
def fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralSpread_6545_9436b9134e = True
    try:
        value_3 = local_t2p_l486_cac44bebe9_1
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_3, True)
        local_t2p_l487_b0a398fc1c_4 = value_4
        value_6 = local_t2p_l487_b0a398fc1c_4
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_6, 0.0, True)
        local_t2p_l488_78b76163f2_7 = value_7
        while True:
            value_9 = local_t2p_l488_78b76163f2_7
            value_10 = value_9 >= 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l485_5c45851d91_0
                value_13 = local_t2p_l487_b0a398fc1c_4
                value_14 = local_t2p_l488_78b76163f2_7
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_13, value_14, True)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda(state, value_12, value_15, True)
                value_17 = local_t2p_l487_b0a398fc1c_4
                value_18 = local_t2p_l488_78b76163f2_7
                value_19 = value_18 + 1.0
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_17, value_19, True)
                local_t2p_l488_78b76163f2_7 = value_20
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
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc = False
def fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc(state, local_t2p_l503_ed16e6bea3_0, local_t2p_l504_6040cb87d3_1):
    "Generated function: fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc"
    global _linked_fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc = True
    _leaf_result = None
    value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_3
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2 = False
def fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1, local_t2p_l546_a6850d7b55_2, local_t2p_l547_9596fa1b52_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2"
    if not _by_value:
        local_t2p_l544_4bfd037262_0 = local_t2p_l544_4bfd037262_0._value if not local_t2p_l544_4bfd037262_0._state else local_t2p_l544_4bfd037262_0.get()
        local_t2p_l545_923cc8f8e1_1 = local_t2p_l545_923cc8f8e1_1._value if not local_t2p_l545_923cc8f8e1_1._state else local_t2p_l545_923cc8f8e1_1.get()
        local_t2p_l546_a6850d7b55_2 = local_t2p_l546_a6850d7b55_2._value if not local_t2p_l546_a6850d7b55_2._state else local_t2p_l546_a6850d7b55_2.get()
        local_t2p_l547_9596fa1b52_3 = local_t2p_l547_9596fa1b52_3._value if not local_t2p_l547_9596fa1b52_3._state else local_t2p_l547_9596fa1b52_3.get()
    global _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2, unit_73e301235121, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2 = True
    try:
        value_5 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = local_t2p_l544_4bfd037262_0
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_5, value_6, True)
        local_t2p_l548_ea772ff224_7 = value_7
        value_9 = local_t2p_l548_ea772ff224_7
        value_10 = value_9 >= 0.0
        if value_10:
            value_11 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
            value_11 = value_11._value if not value_11._state else value_11.get()
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = local_t2p_l548_ea772ff224_7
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
            value_16 = value_12.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            return value_16
        else:
            pass
        value_17 = local_t2p_l545_923cc8f8e1_1
        value_18 = local_t2p_l546_a6850d7b55_2
        value_19 = local_t2p_l547_9596fa1b52_3
        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_17, value_18, value_19, True)
        local_t2p_l549_ee579b0f4e_20 = value_20
        value_22 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = local_t2p_l544_4bfd037262_0
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_22, value_23, True)
        value_25 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
        value_25 = value_25._value if not value_25._state else value_25.get()
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = local_t2p_l549_ee579b0f4e_20
        value_28 = value_26.capacity
        try:
            value_26.cells.append(_Cell(value_27))
            value_29 = len(value_26.cells)
            value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
            if value_26.capacity != value_28:
                value_26.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_30 = local_t2p_l549_ee579b0f4e_20
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128 = False
def fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, local_t2p_l652_5894f26a25_0, local_t2p_l653_07b27e793e_1, local_t2p_l654_678a640f03_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128"
    if not _by_value:
        local_t2p_l652_5894f26a25_0 = local_t2p_l652_5894f26a25_0._value if not local_t2p_l652_5894f26a25_0._state else local_t2p_l652_5894f26a25_0.get()
        local_t2p_l653_07b27e793e_1 = local_t2p_l653_07b27e793e_1._value if not local_t2p_l653_07b27e793e_1._state else local_t2p_l653_07b27e793e_1.get()
        local_t2p_l654_678a640f03_2 = local_t2p_l654_678a640f03_2._value if not local_t2p_l654_678a640f03_2._state else local_t2p_l654_678a640f03_2.get()
    global _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128 = True
    try:
        value_4 = local_t2p_l652_5894f26a25_0
        value_5 = local_t2p_l654_678a640f03_2
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_4, value_5, True)
        local_t2p_l655_353af15445_6 = value_6
        value_8 = local_t2p_l655_353af15445_6
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = None
            try:
                value_13 = local_t2p_l655_353af15445_6
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_12 = value_15
            except PortableFault as value_16:
                value_11 = value_16
                value_12 = None
            value_17 = local_t2p_l652_5894f26a25_0
            value_18 = value_17
            value_19 = local_t2p_l654_678a640f03_2
            value_20 = value_19
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_18, value_20,))
            if value_11 is not None:
                raise value_11
            value_12._cell(6).value = _storage._store_f170232bf178d6(value_12._cell(6).value, value_21)
            value_22 = local_t2p_l655_353af15445_6
            if value_22.tag != 7:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            value_24 = local_t2p_l653_07b27e793e_1
            value_25 = value_24
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, "length", value_26, False, False, True, True)
        else:
            pass
        value_28 = local_t2p_l655_353af15445_6
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc = False
def fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc"
    if not _by_value:
        local_t2p_l684_6b13b4dad6_0 = local_t2p_l684_6b13b4dad6_0._value if not local_t2p_l684_6b13b4dad6_0._state else local_t2p_l684_6b13b4dad6_0.get()
        local_t2p_l685_bed57af6b0_1 = local_t2p_l685_bed57af6b0_1._value if not local_t2p_l685_bed57af6b0_1._state else local_t2p_l685_bed57af6b0_1.get()
    global _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8919_b1cf47f5dc = True
    try:
        value_3 = local_t2p_l684_6b13b4dad6_0
        value_4 = local_t2p_l685_bed57af6b0_1
        value_5 = _Vector([], 0)
        local_t2p_l686_92366ffb5a_5 = _Cell(value_5)
        value_7 = local_t2p_l686_92366ffb5a_5
        value_8 = value_7
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_3, value_4, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20 = False
def fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, local_t2p_l718_7619bdef54_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20"
    if not _by_value:
        local_t2p_l718_7619bdef54_0 = local_t2p_l718_7619bdef54_0._value if not local_t2p_l718_7619bdef54_0._state else local_t2p_l718_7619bdef54_0.get()
    global _linked_fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20 = True
    try:
        value_2 = local_t2p_l718_7619bdef54_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l718_7619bdef54_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_10 = value_9 != ""
            value_5 = value_10
        if value_5:
            value_11 = local_t2p_l718_7619bdef54_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
            value_15 = value_14 + " constructor body is unimplemented"
            value_16 = "t2p: " + value_15
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade = False
def fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3, local_t2p_l761_f1fa3d661f_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade"
    if not _by_value:
        local_t2p_l757_7ae637eae5_0 = local_t2p_l757_7ae637eae5_0._value if not local_t2p_l757_7ae637eae5_0._state else local_t2p_l757_7ae637eae5_0.get()
        local_t2p_l758_dbb6fcd482_1 = local_t2p_l758_dbb6fcd482_1._value if not local_t2p_l758_dbb6fcd482_1._state else local_t2p_l758_dbb6fcd482_1.get()
        local_t2p_l759_cb36c8a1f3_2 = local_t2p_l759_cb36c8a1f3_2._value if not local_t2p_l759_cb36c8a1f3_2._state else local_t2p_l759_cb36c8a1f3_2.get()
        local_t2p_l760_affd952862_3 = local_t2p_l760_affd952862_3._value if not local_t2p_l760_affd952862_3._state else local_t2p_l760_affd952862_3.get()
        local_t2p_l761_f1fa3d661f_4 = local_t2p_l761_f1fa3d661f_4._value if not local_t2p_l761_f1fa3d661f_4._state else local_t2p_l761_f1fa3d661f_4.get()
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade = True
    try:
        value_6 = local_t2p_l757_7ae637eae5_0
        value_7 = local_t2p_l758_dbb6fcd482_1
        value_8 = local_t2p_l759_cb36c8a1f3_2
        value_9 = local_t2p_l760_affd952862_3
        value_10 = local_t2p_l761_f1fa3d661f_4
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8(state, value_6, value_7, value_8, value_9, value_10, True, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_superResult_100484____33c71a2647 = False
def fn_t2p_rt_core_ts_superResult_100484____33c71a2647(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_superResult_100484____33c71a2647"
    if not _by_value:
        local_t2p_l772_01e028b4d2_0 = local_t2p_l772_01e028b4d2_0._value if not local_t2p_l772_01e028b4d2_0._state else local_t2p_l772_01e028b4d2_0.get()
        local_t2p_l773_25a2d54c13_1 = local_t2p_l773_25a2d54c13_1._value if not local_t2p_l773_25a2d54c13_1._state else local_t2p_l773_25a2d54c13_1.get()
    global _linked_fn_t2p_rt_core_ts_superResult_100484____33c71a2647, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_superResult_100484____33c71a2647:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_superResult_100484____33c71a2647 = True
    try:
        value_3 = local_t2p_l772_01e028b4d2_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l772_01e028b4d2_0
            value_8 = local_t2p_l773_25a2d54c13_1
            value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
            value_10 = not (value_9)
            value_6 = value_10
        if value_6:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: replacement super receivers need the derived this/newTarget protocol", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91 = False
def fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91(state, local_t2p_l780_fbfd6948bc_0, local_t2p_l781_c47e86511d_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91"
    if not _by_value:
        local_t2p_l780_fbfd6948bc_0 = local_t2p_l780_fbfd6948bc_0._value if not local_t2p_l780_fbfd6948bc_0._state else local_t2p_l780_fbfd6948bc_0.get()
        local_t2p_l781_c47e86511d_1 = local_t2p_l781_c47e86511d_1._value if not local_t2p_l781_c47e86511d_1._state else local_t2p_l781_c47e86511d_1.get()
    global _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91 = True
    try:
        value_3 = local_t2p_l781_c47e86511d_1
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Right-hand side of 'instanceof' is not callable", True)
            return False
        else:
            pass
        value_7 = local_t2p_l781_c47e86511d_1
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l782_9fb05ece17_11 = value_11
        value_13 = local_t2p_l782_9fb05ece17_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 6
        if value_15:
            value_16 = local_t2p_l780_fbfd6948bc_0
            value_17 = local_t2p_l782_9fb05ece17_11
            if value_17.tag != 6:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_16, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l781_c47e86511d_1
        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_20, True)
        value_22 = not (value_21)
        if value_22:
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Right-hand side of 'instanceof' is not callable", True)
            return False
        else:
            pass
        value_24 = local_t2p_l780_fbfd6948bc_0
        value_25 = value_24.tag
        value_26 = value_25 != 7
        if value_26:
            return False
        else:
            pass
        value_27 = local_t2p_l781_c47e86511d_1
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "prototype", True)
        local_t2p_l783_2669cbf378_28 = value_28
        value_30 = local_t2p_l783_2669cbf378_28
        value_31 = value_30.tag
        value_32 = value_31 != 7
        if value_32:
            value_33 = local_t2p_l783_2669cbf378_28
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33, True)
            value_35 = value_34 + "' in instanceof check"
            value_36 = "Function has non-object prototype '" + value_35
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36, True)
            return False
        else:
            pass
        value_38 = local_t2p_l780_fbfd6948bc_0
        if value_38.tag != 7:
            raise PortableFault(1, None)
        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_39, True)
        local_t2p_l784_c1f4f6aa18_40 = _Cell(value_40)
        while True:
            value_42 = local_t2p_l784_c1f4f6aa18_40._value if not local_t2p_l784_c1f4f6aa18_40._state else local_t2p_l784_c1f4f6aa18_40.get()
            value_43 = value_42.tag
            value_44 = value_43 == 7
            value_45 = value_44
            if not value_45:
                break
            try:
                value_46 = local_t2p_l784_c1f4f6aa18_40._value if not local_t2p_l784_c1f4f6aa18_40._state else local_t2p_l784_c1f4f6aa18_40.get()
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                value_48 = local_t2p_l783_2669cbf378_28
                if value_48.tag != 7:
                    raise PortableFault(1, None)
                value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                value_50 = _reference_identity(value_47) == _reference_identity(value_49)
                if value_50:
                    return True
                else:
                    pass
                value_51 = local_t2p_l784_c1f4f6aa18_40._value if not local_t2p_l784_c1f4f6aa18_40._state else local_t2p_l784_c1f4f6aa18_40.get()
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_52, True)
                local_t2p_l784_c1f4f6aa18_40._value = value_53
                local_t2p_l784_c1f4f6aa18_40._state = 0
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a = False
def fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a(state, local_t2p_l801_04995216b3_0, local_t2p_l802_ff0ab0d4d6_1, local_t2p_l803_d977491218_2, local_t2p_l804_35ac0914a3_3, local_t2p_l805_7b21692dbc_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a"
    if not _by_value:
        local_t2p_l801_04995216b3_0 = local_t2p_l801_04995216b3_0._value if not local_t2p_l801_04995216b3_0._state else local_t2p_l801_04995216b3_0.get()
        local_t2p_l802_ff0ab0d4d6_1 = local_t2p_l802_ff0ab0d4d6_1._value if not local_t2p_l802_ff0ab0d4d6_1._state else local_t2p_l802_ff0ab0d4d6_1.get()
        local_t2p_l803_d977491218_2 = local_t2p_l803_d977491218_2._value if not local_t2p_l803_d977491218_2._state else local_t2p_l803_d977491218_2.get()
        local_t2p_l804_35ac0914a3_3 = local_t2p_l804_35ac0914a3_3._value if not local_t2p_l804_35ac0914a3_3._state else local_t2p_l804_35ac0914a3_3.get()
        local_t2p_l805_7b21692dbc_4 = local_t2p_l805_7b21692dbc_4._value if not local_t2p_l805_7b21692dbc_4._state else local_t2p_l805_7b21692dbc_4.get()
    global _linked_fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a = True
    try:
        value_6 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
        value_6 = value_6._value if not value_6._state else value_6.get()
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l801_04995216b3_0
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_11 = None
        try:
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l801_04995216b3_0
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15._value if not value_15._state else value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l802_ff0ab0d4d6_1
                value_19 = local_t2p_l801_04995216b3_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l803_d977491218_2
                value_23 = local_t2p_l804_35ac0914a3_3
                value_24 = local_t2p_l805_7b21692dbc_4
                if value_18 is None:
                    raise PortableFault(1, None)
                value_25 = value_18.invoke(value_21, value_22, value_23, value_24)
                if value_13 is not None:
                    raise value_13
                value_14._cell(3).value = value_25
            except _Thrown as value_12:
                raise
        except BaseException as value_12:
            value_11 = value_12
        if not isinstance(value_11, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_11):
                    value_26 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
                    value_26 = value_26._value if not value_26._state else value_26.get()
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = len(value_27.cells)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    value_30 = value_29 > 0
                    if value_30:
                        value_31 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
                        value_31 = value_31._value if not value_31._state else value_31.get()
                        value_32 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f
                        value_32 = value_32._value if not value_32._state else value_32.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = len(value_33.cells)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        value_36 = value_35 - 1
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_38 = value_31._value if not value_31._state else value_31.get()
                        if value_37 < 0 or value_37 > len(value_38.cells):
                            raise PortableFault(1, None)
                        for value_39 in value_38.cells[value_37:]:
                            value_39.clear()
                        del value_38.cells[value_37:]
                    else:
                        pass
            except BaseException as value_12:
                value_11 = value_12
        if value_11 is not None:
            raise value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33 = False
def fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33(state, local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1, local_t2p_l832_11000a4a39_2, local_t2p_l833_1647a4a6e9_3, local_t2p_l834_20f6b72b5c_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33"
    if not _by_value:
        local_t2p_l830_503ec3ddf1_0 = local_t2p_l830_503ec3ddf1_0._value if not local_t2p_l830_503ec3ddf1_0._state else local_t2p_l830_503ec3ddf1_0.get()
        local_t2p_l831_ccd751c3fb_1 = local_t2p_l831_ccd751c3fb_1._value if not local_t2p_l831_ccd751c3fb_1._state else local_t2p_l831_ccd751c3fb_1.get()
        local_t2p_l832_11000a4a39_2 = local_t2p_l832_11000a4a39_2._value if not local_t2p_l832_11000a4a39_2._state else local_t2p_l832_11000a4a39_2.get()
        local_t2p_l833_1647a4a6e9_3 = local_t2p_l833_1647a4a6e9_3._value if not local_t2p_l833_1647a4a6e9_3._state else local_t2p_l833_1647a4a6e9_3.get()
        local_t2p_l834_20f6b72b5c_4 = local_t2p_l834_20f6b72b5c_4._value if not local_t2p_l834_20f6b72b5c_4._state else local_t2p_l834_20f6b72b5c_4.get()
    global _linked_fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33 = True
    try:
        value_6 = state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = value_6.tag
        value_8 = value_7 == 0
        if value_8:
            def value_9():
                def invoke(argument0, argument1):
                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_9()
                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_errorStackGet_107542____9ef2c21a1e), (state, ))
            value_10 = value_9()
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_10, True)
            state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7.value = value_11
            def value_12():
                def invoke(argument0, argument1):
                    return unit_73e301235121.fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_12()
                return _Function(unit_73e301235121.fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef), (state, ))
            value_13 = value_12()
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_13, True)
            state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c.value = value_14
            value_15 = state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, value_15, "", 0.0, True)
            value_17 = state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, value_17, "", 1.0, True)
        else:
            pass
        value_19 = local_t2p_l830_503ec3ddf1_0
        value_20 = state.global_t2p_rt_core_ts_stackGetter_107438____fd6e5482e7
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = state.global_t2p_rt_core_ts_stackSetter_107487____2094d6ff6c
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_19, "stack", value_20, value_21, False, True)
        value_23 = local_t2p_l831_ccd751c3fb_1
        value_24 = local_t2p_l832_11000a4a39_2
        value_25 = local_t2p_l833_1647a4a6e9_3
        value_26 = local_t2p_l834_20f6b72b5c_4
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(value_23, value_24, value_25, value_26)
        local_t2p_l835_11a38ffe53_27 = _Cell(value_27)
        value_29 = local_t2p_l835_11a38ffe53_27
        value_30 = value_29
        local_t2p_l836_70b0063153_30 = value_30
        value_32 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = local_t2p_l830_503ec3ddf1_0
        value_34 = local_t2p_l836_70b0063153_30
        if not isinstance(value_32, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_32.check(state._heap, value_33, 1, "t2p: invalid weak-table handle")
        value_32.set_entry(value_33, value_34)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb = False
def fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb(state, local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb"
    if not _by_value:
        local_t2p_l921_7b8cf40a5a_0 = local_t2p_l921_7b8cf40a5a_0._value if not local_t2p_l921_7b8cf40a5a_0._state else local_t2p_l921_7b8cf40a5a_0.get()
    global _linked_fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb = True
    try:
        value_3 = local_t2p_l921_7b8cf40a5a_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, value_3, "toString", True)
        local_t2p_l923_8eaca52f49_4 = value_4
        value_6 = local_t2p_l923_8eaca52f49_4
        value_7 = value_6.tag
        value_8 = value_7 == 6
        if value_8:
            value_10 = local_t2p_l923_8eaca52f49_4
            if value_10.tag != 6:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_11, True)
            value_13 = value_12
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_9 = value_14
        else:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_9 = value_15
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf = False
def fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf(state, local_t2p_l1099_8ad209721c_0, local_t2p_l1100_f951e1fb31_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf"
    if not _by_value:
        local_t2p_l1099_8ad209721c_0 = local_t2p_l1099_8ad209721c_0._value if not local_t2p_l1099_8ad209721c_0._state else local_t2p_l1099_8ad209721c_0.get()
        local_t2p_l1100_f951e1fb31_1 = local_t2p_l1100_f951e1fb31_1._value if not local_t2p_l1100_f951e1fb31_1._state else local_t2p_l1100_f951e1fb31_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf = True
    try:
        value_3 = local_t2p_l1099_8ad209721c_0
        value_4 = value_3.tag
        value_5 = value_4 == 8
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l1100_f951e1fb31_1
            value_8 = value_7.tag
            value_9 = value_8 == 8
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l1099_8ad209721c_0
            if value_10.tag != 8:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = local_t2p_l1100_f951e1fb31_1
            if value_12.tag != 8:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, value_11, value_13, True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l1099_8ad209721c_0
        value_16 = value_15.tag
        value_17 = value_16 == 8
        if value_17:
            value_18 = local_t2p_l1099_8ad209721c_0
            if value_18.tag != 8:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_20 = local_t2p_l1100_f951e1fb31_1
            value_21 = fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d(state, value_19, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l1100_f951e1fb31_1
        value_23 = value_22.tag
        value_24 = value_23 == 8
        if value_24:
            value_25 = local_t2p_l1100_f951e1fb31_1
            if value_25.tag != 8:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = local_t2p_l1099_8ad209721c_0
            value_28 = fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d(state, value_26, value_27, True)
            local_t2p_l1101_34f40f1705_28 = value_28
            value_30 = local_t2p_l1101_34f40f1705_28
            value_31 = value_30 == 0.0
            if value_31:
                value_32 = 0.0
            else:
                value_33 = local_t2p_l1101_34f40f1705_28
                value_34 = -(value_33)
                value_32 = value_34
            return value_32
        else:
            pass
        if 0.0 == 0.0:
            value_35 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_35 = 0.0 / 0.0
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d = False
def fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d(state, local_t2p_l1102_f3c56e2d52_0, local_t2p_l1103_a74c1398dc_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d"
    if not _by_value:
        local_t2p_l1102_f3c56e2d52_0 = local_t2p_l1102_f3c56e2d52_0._value if not local_t2p_l1102_f3c56e2d52_0._state else local_t2p_l1102_f3c56e2d52_0.get()
        local_t2p_l1103_a74c1398dc_1 = local_t2p_l1103_a74c1398dc_1._value if not local_t2p_l1103_a74c1398dc_1._state else local_t2p_l1103_a74c1398dc_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_bigintCompareWith_144112__d96bc3339d = True
    try:
        value_3 = local_t2p_l1103_a74c1398dc_1
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_6 = local_t2p_l1103_a74c1398dc_1
            if value_6.tag != 4:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, value_7, True)
            local_t2p_l1104_b2e9ccb814_8 = value_8
            value_10 = local_t2p_l1104_b2e9ccb814_8
            value_11 = value_10.tag
            value_12 = value_11 != 8
            if value_12:
                if 0.0 == 0.0:
                    value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_13 = 0.0 / 0.0
                return value_13
            else:
                pass
            value_14 = local_t2p_l1102_f3c56e2d52_0
            value_15 = local_t2p_l1104_b2e9ccb814_8
            if value_15.tag != 8:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, value_14, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l1103_a74c1398dc_1
        value_19 = value_18.tag
        value_20 = value_19 == 6
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l1103_a74c1398dc_1
            value_23 = value_22.tag
            value_24 = value_23 == 7
            value_21 = value_24
        value_25 = value_21
        if not value_21:
            value_26 = local_t2p_l1103_a74c1398dc_1
            value_27 = value_26.tag
            value_28 = value_27 == 8
            value_25 = value_28
        if value_25:
            if 0.0 == 0.0:
                value_29 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_29 = 0.0 / 0.0
            return value_29
        else:
            pass
        value_30 = local_t2p_l1102_f3c56e2d52_0
        value_31 = local_t2p_l1103_a74c1398dc_1
        value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf(state, value_30, value_32, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b = False
def fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b(state, local_t2p_l1179_e093c216ba_0, local_t2p_l1180_69ee3a64e9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b"
    if not _by_value:
        local_t2p_l1179_e093c216ba_0 = local_t2p_l1179_e093c216ba_0._value if not local_t2p_l1179_e093c216ba_0._state else local_t2p_l1179_e093c216ba_0.get()
        local_t2p_l1180_69ee3a64e9_1 = local_t2p_l1180_69ee3a64e9_1._value if not local_t2p_l1180_69ee3a64e9_1._state else local_t2p_l1180_69ee3a64e9_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b, unit_524762336638, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintExponentiate_152234_0c0cc72f6b = True
    try:
        value_3 = local_t2p_l1180_69ee3a64e9_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_6, "Exponent must be positive", True)
            value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_7, True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l1180_69ee3a64e9_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        if value_16:
            value_17 = "1"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_17,))
            return value_18
        else:
            pass
        value_19 = local_t2p_l1179_e093c216ba_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
            return value_27
        else:
            pass
        value_28 = local_t2p_l1179_e093c216ba_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = float(value_33)
        value_35 = value_34 == 1.0
        value_36 = value_35
        if value_35:
            value_37 = local_t2p_l1179_e093c216ba_0
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = 0.0
            if math.isnan(value_41):
                value_41 = 0
            elif math.isinf(value_41):
                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
            else:
                value_41 = int(value_41)
            value_42 = int(value_41) & ((1 << 64) - 1)
            if value_42 < 0 or value_42 >= len(value_40.cells):
                raise PortableFault(1, None)
            value_43 = value_40.cells[value_42]
            value_43 = value_43._value if not value_43._state else value_43.get()
            value_44 = value_43 == 1.0
            value_36 = value_44
        if value_36:
            value_45 = local_t2p_l1179_e093c216ba_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
            value_48 = value_47
            if value_47:
                value_49 = local_t2p_l1180_69ee3a64e9_1
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = 0.0
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_54 < 0 or value_54 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_55 = value_52.cells[value_54]
                value_55 = value_55._value if not value_55._state else value_55.get()
                if 2.0 == 0.0:
                    value_56 = float('nan')
                else:
                    try:
                        value_56 = math.fmod(value_55, 2.0)
                    except ValueError:
                        value_56 = float('nan')
                value_57 = value_56 == 0.0
                value_48 = value_57
            if value_48:
                value_58 = "1"
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_58,))
                return value_59
            else:
                pass
            value_60 = local_t2p_l1179_e093c216ba_0
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
            value_63 = local_t2p_l1179_e093c216ba_0
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_62, value_65, True)
            return value_66
        else:
            pass
        value_67 = local_t2p_l1180_69ee3a64e9_1
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_69, True)
        value_71 = value_70 > 1.0
        if value_71:
            value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
            return value_72
        else:
            pass
        value_73 = local_t2p_l1180_69ee3a64e9_1
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = len(value_76.cells)
        value_78 = int(value_77) & ((1 << 64) - 1)
        value_79 = float(value_78)
        value_80 = value_79 == 1.0
        value_81 = value_80
        if value_80:
            value_82 = local_t2p_l1180_69ee3a64e9_1
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = 0.0
            if math.isnan(value_86):
                value_86 = 0
            elif math.isinf(value_86):
                value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
            else:
                value_86 = int(value_86)
            value_87 = int(value_86) & ((1 << 64) - 1)
            if value_87 < 0 or value_87 >= len(value_85.cells):
                raise PortableFault(1, None)
            value_88 = value_85.cells[value_87]
            value_88 = value_88._value if not value_88._state else value_88.get()
            value_89 = value_88 == 1.0
            value_81 = value_89
        if value_81:
            value_90 = local_t2p_l1179_e093c216ba_0
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
            value_93 = local_t2p_l1179_e093c216ba_0
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
            value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_92, value_95, True)
            return value_96
        else:
            pass
        value_97 = local_t2p_l1180_69ee3a64e9_1
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
        value_100 = state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548
        value_100 = value_100._value if not value_100._state else value_100.get()
        value_101 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_100, True)
        value_102 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_99, value_101, True)
        value_103 = value_102 >= 0.0
        if value_103:
            value_104 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
            return value_104
        else:
            pass
        value_105 = local_t2p_l1180_69ee3a64e9_1
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
        value_108 = unit_de618a50001c.fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, value_107, True)
        local_t2p_l1181_a60fc97425_108 = value_108
        value_110 = local_t2p_l1179_e093c216ba_0
        if value_110 is None:
            raise PortableFault(1, None)
        value_111 = value_110._value if not value_110._state else value_110.get()
        value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
        if value_112 is None:
            raise PortableFault(1, None)
        value_113 = value_112._value if not value_112._state else value_112.get()
        value_114 = len(value_113.cells)
        value_115 = int(value_114) & ((1 << 64) - 1)
        value_116 = float(value_115)
        value_117 = value_116 == 1.0
        value_118 = value_117
        if value_117:
            value_119 = local_t2p_l1179_e093c216ba_0
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = (value_120._fields[1].get() if value_120._addressed & (1 << 1) else value_120._fields[1])
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = 0.0
            if math.isnan(value_123):
                value_123 = 0
            elif math.isinf(value_123):
                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
            else:
                value_123 = int(value_123)
            value_124 = int(value_123) & ((1 << 64) - 1)
            if value_124 < 0 or value_124 >= len(value_122.cells):
                raise PortableFault(1, None)
            value_125 = value_122.cells[value_124]
            value_125 = value_125._value if not value_125._state else value_125.get()
            value_126 = value_125 == 2.0
            value_118 = value_126
        if value_118:
            value_127 = local_t2p_l1181_a60fc97425_108
            value_128 = local_t2p_l1181_a60fc97425_108
            if 64.0 == 0.0:
                value_129 = float('nan')
            else:
                try:
                    value_129 = math.fmod(value_128, 64.0)
                except ValueError:
                    value_129 = float('nan')
            value_130 = value_127 - value_129
            if 64.0 == 0.0:
                value_131 = float('nan') if value_130 == 0.0 or math.isnan(value_130) else math.copysign(float('inf'), value_130 * math.copysign(1.0, 64.0))
            else:
                value_131 = value_130 / 64.0
            value_132 = 1.0 + value_131
            local_t2p_l1182_251035fd7c_132 = value_132
            value_134 = local_t2p_l1182_251035fd7c_132
            value_135 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577
            value_135 = value_135._value if not value_135._state else value_135.get()
            value_136 = value_134 > value_135
            if value_136:
                value_137 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                return value_137
            else:
                pass
            value_138 = local_t2p_l1179_e093c216ba_0
            if value_138 is None:
                raise PortableFault(1, None)
            value_139 = value_138._value if not value_138._state else value_138.get()
            value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
            value_141 = value_140
            if value_140:
                value_142 = local_t2p_l1181_a60fc97425_108
                if 2.0 == 0.0:
                    value_143 = float('nan')
                else:
                    try:
                        value_143 = math.fmod(value_142, 2.0)
                    except ValueError:
                        value_143 = float('nan')
                value_144 = value_143 == 1.0
                value_141 = value_144
            value_145 = _Cell(1.0)
            value_146 = _Vector([value_145], 1)
            local_t2p_l1183_8fe28f77ba_146 = _Cell(value_146)
            value_148 = local_t2p_l1183_8fe28f77ba_146
            value_149 = value_148
            value_150 = local_t2p_l1181_a60fc97425_108
            value_151 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_149, value_150, True)
            value_152 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_141, value_151, True)
            return value_152
        else:
            pass
        value_153 = _Vector([], 0)
        local_t2p_l1184_b10d0301a2_153 = _Cell(value_153)
        value_155 = local_t2p_l1184_b10d0301a2_153
        value_156 = value_155
        value_157 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_156)
        local_t2p_l1185_7b73861719_157 = _Cell(value_157)
        value_159 = local_t2p_l1185_7b73861719_157
        value_160 = value_159
        local_t2p_l1186_950a6d2e5f_160 = _Cell(value_160)
        local_t2p_l1187_2a81d63ded_161 = False
        value_163 = local_t2p_l1179_e093c216ba_0
        local_t2p_l1188_6e0034f751_163 = _Cell(value_163)
        value_165 = local_t2p_l1181_a60fc97425_108
        if 2.0 == 0.0:
            value_166 = float('nan')
        else:
            try:
                value_166 = math.fmod(value_165, 2.0)
            except ValueError:
                value_166 = float('nan')
        value_167 = value_166 == 1.0
        if value_167:
            value_168 = local_t2p_l1179_e093c216ba_0
            local_t2p_l1186_950a6d2e5f_160._value = value_168
            local_t2p_l1186_950a6d2e5f_160._state = 0
            local_t2p_l1187_2a81d63ded_161 = True
        else:
            pass
        value_169 = local_t2p_l1181_a60fc97425_108
        value_170 = local_t2p_l1181_a60fc97425_108
        if 2.0 == 0.0:
            value_171 = float('nan')
        else:
            try:
                value_171 = math.fmod(value_170, 2.0)
            except ValueError:
                value_171 = float('nan')
        value_172 = value_169 - value_171
        if 2.0 == 0.0:
            value_173 = float('nan') if value_172 == 0.0 or math.isnan(value_172) else math.copysign(float('inf'), value_172 * math.copysign(1.0, 2.0))
        else:
            value_173 = value_172 / 2.0
        local_t2p_l1181_a60fc97425_108 = value_173
        while True:
            value_174 = local_t2p_l1181_a60fc97425_108
            value_175 = value_174 != 0.0
            value_176 = value_175
            if not value_176:
                break
            try:
                value_177 = local_t2p_l1188_6e0034f751_163._value if not local_t2p_l1188_6e0034f751_163._state else local_t2p_l1188_6e0034f751_163.get()
                value_178 = local_t2p_l1188_6e0034f751_163._value if not local_t2p_l1188_6e0034f751_163._state else local_t2p_l1188_6e0034f751_163.get()
                value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, value_177, value_178, True)
                local_t2p_l1188_6e0034f751_163._value = value_179
                local_t2p_l1188_6e0034f751_163._state = 0
                value_180 = local_t2p_l1181_a60fc97425_108
                if 2.0 == 0.0:
                    value_181 = float('nan')
                else:
                    try:
                        value_181 = math.fmod(value_180, 2.0)
                    except ValueError:
                        value_181 = float('nan')
                value_182 = value_181 == 1.0
                if value_182:
                    value_183 = local_t2p_l1187_2a81d63ded_161
                    value_184 = not (value_183)
                    if value_184:
                        value_185 = local_t2p_l1188_6e0034f751_163._value if not local_t2p_l1188_6e0034f751_163._state else local_t2p_l1188_6e0034f751_163.get()
                        local_t2p_l1186_950a6d2e5f_160._value = value_185
                        local_t2p_l1186_950a6d2e5f_160._state = 0
                        local_t2p_l1187_2a81d63ded_161 = True
                    else:
                        value_186 = local_t2p_l1186_950a6d2e5f_160._value if not local_t2p_l1186_950a6d2e5f_160._state else local_t2p_l1186_950a6d2e5f_160.get()
                        value_187 = local_t2p_l1188_6e0034f751_163._value if not local_t2p_l1188_6e0034f751_163._state else local_t2p_l1188_6e0034f751_163.get()
                        value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, value_186, value_187, True)
                        local_t2p_l1186_950a6d2e5f_160._value = value_188
                        local_t2p_l1186_950a6d2e5f_160._state = 0
                else:
                    pass
                value_189 = local_t2p_l1181_a60fc97425_108
                value_190 = local_t2p_l1181_a60fc97425_108
                if 2.0 == 0.0:
                    value_191 = float('nan')
                else:
                    try:
                        value_191 = math.fmod(value_190, 2.0)
                    except ValueError:
                        value_191 = float('nan')
                value_192 = value_189 - value_191
                if 2.0 == 0.0:
                    value_193 = float('nan') if value_192 == 0.0 or math.isnan(value_192) else math.copysign(float('inf'), value_192 * math.copysign(1.0, 2.0))
                else:
                    value_193 = value_192 / 2.0
                local_t2p_l1181_a60fc97425_108 = value_193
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
        value_194 = local_t2p_l1186_950a6d2e5f_160._value if not local_t2p_l1186_950a6d2e5f_160._state else local_t2p_l1186_950a6d2e5f_160.get()
        if value_194 is None:
            raise PortableFault(1, None)
        value_195 = value_194._value if not value_194._state else value_194.get()
        value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
        value_197 = local_t2p_l1186_950a6d2e5f_160._value if not local_t2p_l1186_950a6d2e5f_160._state else local_t2p_l1186_950a6d2e5f_160.get()
        if value_197 is None:
            raise PortableFault(1, None)
        value_198 = value_197._value if not value_197._state else value_197.get()
        value_199 = (value_198._fields[1].get() if value_198._addressed & (1 << 1) else value_198._fields[1])
        value_200 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_196, value_199, True)
        return value_200
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, local_t2p_l1245_da2743213b_0, local_t2p_l1246_5287da8115_1, local_t2p_l1247_0bd84eebd7_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unpaired_160080____39e68c669e"
    if not _by_value:
        local_t2p_l1245_da2743213b_0 = local_t2p_l1245_da2743213b_0._value if not local_t2p_l1245_da2743213b_0._state else local_t2p_l1245_da2743213b_0.get()
        local_t2p_l1246_5287da8115_1 = local_t2p_l1246_5287da8115_1._value if not local_t2p_l1246_5287da8115_1._state else local_t2p_l1246_5287da8115_1.get()
        local_t2p_l1247_0bd84eebd7_2 = local_t2p_l1247_0bd84eebd7_2._value if not local_t2p_l1247_0bd84eebd7_2._state else local_t2p_l1247_0bd84eebd7_2.get()
    try:
        value_4 = local_t2p_l1245_da2743213b_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l1246_5287da8115_1
        value_7 = value_6
        if math.isnan(value_7):
            value_7 = 0
        elif math.isinf(value_7):
            value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
        else:
            value_7 = int(value_7)
        value_8 = int(value_7) & ((1 << 64) - 1)
        if value_8 < 0 or value_8 >= len(value_5.cells):
            raise PortableFault(1, None)
        value_9 = value_5.cells[value_8]
        value_9 = value_9._value if not value_9._state else value_9.get()
        local_t2p_l1248_b638bb0326_9 = value_9
        value_11 = local_t2p_l1248_b638bb0326_9
        value_12 = value_11 < 55296.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l1248_b638bb0326_9
            value_15 = value_14 > 57343.0
            value_13 = value_15
        if value_13:
            return False
        else:
            pass
        value_16 = local_t2p_l1248_b638bb0326_9
        value_17 = value_16 > 56319.0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l1246_5287da8115_1
            value_20 = value_19 + 1.0
            value_21 = local_t2p_l1247_0bd84eebd7_2
            value_22 = value_20 >= value_21
            value_18 = value_22
        value_23 = value_18
        if not value_18:
            value_24 = local_t2p_l1245_da2743213b_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = local_t2p_l1246_5287da8115_1
            value_27 = value_26 + 1.0
            value_28 = value_27
            if math.isnan(value_28):
                value_28 = 0
            elif math.isinf(value_28):
                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
            else:
                value_28 = int(value_28)
            value_29 = int(value_28) & ((1 << 64) - 1)
            if value_29 < 0 or value_29 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_30 = value_25.cells[value_29]
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = value_30 < 56320.0
            value_23 = value_31
        value_32 = value_23
        if not value_23:
            value_33 = local_t2p_l1245_da2743213b_0
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = local_t2p_l1246_5287da8115_1
            value_36 = value_35 + 1.0
            value_37 = value_36
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            if value_38 < 0 or value_38 >= len(value_34.cells):
                raise PortableFault(1, None)
            value_39 = value_34.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = value_39 > 57343.0
            value_32 = value_40
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f"
    if not _by_value:
        local_t2p_l1296_9c730cf0af_0 = local_t2p_l1296_9c730cf0af_0._value if not local_t2p_l1296_9c730cf0af_0._state else local_t2p_l1296_9c730cf0af_0.get()
        local_t2p_l1297_92a6578337_1 = local_t2p_l1297_92a6578337_1._value if not local_t2p_l1297_92a6578337_1._state else local_t2p_l1297_92a6578337_1.get()
        local_t2p_l1298_908198bfe8_2 = local_t2p_l1298_908198bfe8_2._value if not local_t2p_l1298_908198bfe8_2._state else local_t2p_l1298_908198bfe8_2.get()
    try:
        value_4 = local_t2p_l1298_908198bfe8_2
        value_5 = value_4 < 0.0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l1298_908198bfe8_2
            value_8 = local_t2p_l1297_92a6578337_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 + value_12
            value_14 = local_t2p_l1296_9c730cf0af_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 > value_18
            value_6 = value_19
        if value_6:
            return False
        else:
            pass
        local_t2p_l1299_edf5fcfe9a_19 = 0.0
        while True:
            value_21 = local_t2p_l1299_edf5fcfe9a_19
            value_22 = local_t2p_l1297_92a6578337_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l1296_9c730cf0af_0
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l1298_908198bfe8_2
                value_32 = local_t2p_l1299_edf5fcfe9a_19
                value_33 = value_31 + value_32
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
                value_36 = value_30.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                value_37 = local_t2p_l1297_92a6578337_1
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l1299_edf5fcfe9a_19
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_42 = value_38.cells[value_41]
                value_42 = value_42._value if not value_42._state else value_42.get()
                value_43 = value_36 != value_42
                if value_43:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l1299_edf5fcfe9a_19
                value_45 = value_44 + 1.0
                local_t2p_l1299_edf5fcfe9a_19 = value_45
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f = False
def fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f(state, local_t2p_l1368_9f37d3b063_0, local_t2p_l1369_e6ab000651_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f"
    if not _by_value:
        local_t2p_l1368_9f37d3b063_0 = local_t2p_l1368_9f37d3b063_0._value if not local_t2p_l1368_9f37d3b063_0._state else local_t2p_l1368_9f37d3b063_0.get()
        local_t2p_l1369_e6ab000651_1 = local_t2p_l1369_e6ab000651_1._value if not local_t2p_l1369_e6ab000651_1._state else local_t2p_l1369_e6ab000651_1.get()
    global _linked_fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSubstr_170283____c9aea3df1f = True
    try:
        value_3 = local_t2p_l1368_9f37d3b063_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "substr", True)
        local_t2p_l1370_e51ccdc48c_4 = value_4
        value_6 = local_t2p_l1369_e6ab000651_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l1370_e51ccdc48c_4
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_7, value_12, 0.0, True)
        local_t2p_l1371_3aa010e72e_13 = value_13
        value_15 = local_t2p_l1369_e6ab000651_1
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        local_t2p_l1372_b4130465be_16 = value_16
        value_18 = local_t2p_l1372_b4130465be_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_22 = local_t2p_l1370_e51ccdc48c_4
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_21 = value_26
        else:
            value_27 = local_t2p_l1372_b4130465be_16
            value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_27, True)
            value_21 = value_28
        local_t2p_l1373_3dd7f02064_28 = value_21
        value_30 = local_t2p_l1371_3aa010e72e_13
        value_31 = local_t2p_l1373_3dd7f02064_28
        value_32 = local_t2p_l1370_e51ccdc48c_4
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_31, 0.0, value_36, True)
        value_38 = value_30 + value_37
        value_39 = local_t2p_l1371_3aa010e72e_13
        value_40 = local_t2p_l1370_e51ccdc48c_4
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = len(value_41.cells)
        value_43 = int(value_42) & ((1 << 64) - 1)
        value_44 = float(value_43)
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_38, value_39, value_44, True)
        local_t2p_l1374_66dc219c2c_45 = value_45
        value_47 = local_t2p_l1370_e51ccdc48c_4
        value_48 = local_t2p_l1371_3aa010e72e_13
        value_49 = local_t2p_l1374_66dc219c2c_45
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_47, value_48, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af = False
def fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af(state, local_t2p_l1494_94e871ed7a_0, local_t2p_l1495_4f1b626b35_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af"
    if not _by_value:
        local_t2p_l1494_94e871ed7a_0 = local_t2p_l1494_94e871ed7a_0._value if not local_t2p_l1494_94e871ed7a_0._state else local_t2p_l1494_94e871ed7a_0.get()
        local_t2p_l1495_4f1b626b35_1 = local_t2p_l1495_4f1b626b35_1._value if not local_t2p_l1495_4f1b626b35_1._state else local_t2p_l1495_4f1b626b35_1.get()
    global _linked_fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af = True
    try:
        value_3 = local_t2p_l1494_94e871ed7a_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1495_4f1b626b35_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l1496_8947c97303_6 = value_6
        value_8 = local_t2p_l1496_8947c97303_6
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l1496_8947c97303_6
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "flags", True)
            value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_11, True)
            local_t2p_l1497_9cb091352b_12 = value_12
            value_14 = local_t2p_l1497_9cb091352b_12
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
            value_16 = value_15.encode('utf-16-le')
            def value_17(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_18 = value_17(value_16)
            local_t2p_l1498_b2674d39a4_18 = _Cell(value_18)
            value_20 = local_t2p_l1498_b2674d39a4_18
            value_21 = value_20
            value_22 = _Cell(103.0)
            value_23 = _Vector([value_22], 1)
            local_t2p_l1499_42784488eb_23 = _Cell(value_23)
            value_25 = local_t2p_l1499_42784488eb_23
            value_26 = value_25
            value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_21, value_26, 0.0, True)
            value_28 = value_27 < 0.0
            if value_28:
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "String.prototype.replaceAll called with a non-global RegExp argument", True)
                return value_29
            else:
                pass
        else:
            pass
        value_30 = local_t2p_l1496_8947c97303_6
        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_30, "replace", True)
        local_t2p_l1500_256fbf4309_31 = value_31
        value_33 = local_t2p_l1500_256fbf4309_31
        value_34 = value_33.tag
        value_35 = value_34 != 0
        if value_35:
            value_36 = local_t2p_l1500_256fbf4309_31
            value_37 = local_t2p_l1496_8947c97303_6
            value_38 = local_t2p_l1494_94e871ed7a_0
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l1495_4f1b626b35_1
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_40, 1.0, True)
            value_42 = _Cell(value_41)
            value_43 = _Vector([value_39, value_42], 2)
            local_t2p_l1501_29f929da22_43 = _Cell(value_43)
            value_45 = local_t2p_l1501_29f929da22_43
            value_46 = value_45
            value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_46, True)
            return value_47
        else:
            pass
        value_48 = local_t2p_l1494_94e871ed7a_0
        value_49 = local_t2p_l1495_4f1b626b35_1
        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e(state, value_48, value_49, "replaceAll", True, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4 = False
def fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4"
    if not _by_value:
        local_t2p_l1539_13f4ece946_0 = local_t2p_l1539_13f4ece946_0._value if not local_t2p_l1539_13f4ece946_0._state else local_t2p_l1539_13f4ece946_0.get()
        local_t2p_l1540_6320537a83_1 = local_t2p_l1540_6320537a83_1._value if not local_t2p_l1540_6320537a83_1._state else local_t2p_l1540_6320537a83_1.get()
    global _linked_fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringLocaleCompare_18139_3cc93dc0a4 = True
    try:
        value_3 = local_t2p_l1539_13f4ece946_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "localeCompare", True)
        local_t2p_l1541_ba1e5be0e1_4 = value_4
        value_6 = local_t2p_l1540_6320537a83_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7, True)
        value_9 = value_8.encode('utf-16-le')
        def value_10(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_11 = value_10(value_9)
        local_t2p_l1542_f50184dca6_11 = _Cell(value_11)
        value_13 = local_t2p_l1542_f50184dca6_11
        value_14 = value_13
        local_t2p_l1543_5841177602_14 = value_14
        value_16 = local_t2p_l1540_6320537a83_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        local_t2p_l1544_fd520a9449_17 = value_17
        value_19 = local_t2p_l1544_fd520a9449_17
        value_20 = value_19.tag
        value_21 = value_20 != 0
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l1544_fd520a9449_17
            value_24 = value_23.tag
            value_25 = value_24 != 4
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l1544_fd520a9449_17
                if value_27.tag != 4:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                value_29 = value_28 != "en"
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l1544_fd520a9449_17
                    if value_31.tag != 4:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    value_33 = value_32 != "en-US"
                    value_30 = value_33
                value_26 = value_30
            value_22 = value_26
        value_34 = value_22
        if not value_22:
            value_35 = local_t2p_l1540_6320537a83_1
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_35, 2.0, True)
            value_37 = value_36.tag
            value_38 = value_37 != 0
            value_34 = value_38
        if value_34:
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: localeCompare with another locale or with options is not translated yet", True)
            return value_39
        else:
            pass
        local_t2p_l1545_5900c977cb_39 = 0.0
        local_t2p_l1546_4e29da307b_40 = 0.0
        local_t2p_l1547_fc82b9e6d7_41 = 0.0
        while True:
            value_43 = True
            if not value_43:
                break
            try:
                while True:
                    value_44 = local_t2p_l1545_5900c977cb_39
                    value_45 = local_t2p_l1541_ba1e5be0e1_4
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = len(value_46.cells)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    value_49 = float(value_48)
                    value_50 = value_44 < value_49
                    value_51 = value_50
                    if value_50:
                        value_52 = local_t2p_l1541_ba1e5be0e1_4
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = local_t2p_l1545_5900c977cb_39
                        value_55 = value_54
                        if math.isnan(value_55):
                            value_55 = 0
                        elif math.isinf(value_55):
                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                        else:
                            value_55 = int(value_55)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        if value_56 < 0 or value_56 >= len(value_53.cells):
                            raise PortableFault(1, None)
                        value_57 = value_53.cells[value_56]
                        value_57 = value_57._value if not value_57._state else value_57.get()
                        value_58 = value_57 < 128.0
                        value_51 = value_58
                    value_59 = value_51
                    if value_51:
                        value_60 = local_t2p_l1541_ba1e5be0e1_4
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_62 = local_t2p_l1545_5900c977cb_39
                        value_63 = value_62
                        if math.isnan(value_63):
                            value_63 = 0
                        elif math.isinf(value_63):
                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                        else:
                            value_63 = int(value_63)
                        value_64 = int(value_63) & ((1 << 64) - 1)
                        if value_64 < 0 or value_64 >= len(value_61.cells):
                            raise PortableFault(1, None)
                        value_65 = value_61.cells[value_64]
                        value_65 = value_65._value if not value_65._state else value_65.get()
                        value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, value_65, True)
                        value_67 = value_66 == 0.0
                        value_59 = value_67
                    value_68 = value_59
                    if not value_68:
                        break
                    try:
                        value_69 = local_t2p_l1545_5900c977cb_39
                        value_70 = value_69 + 1.0
                        local_t2p_l1545_5900c977cb_39 = value_70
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
                while True:
                    value_71 = local_t2p_l1546_4e29da307b_40
                    value_72 = local_t2p_l1543_5841177602_14
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_77 = value_71 < value_76
                    value_78 = value_77
                    if value_77:
                        value_79 = local_t2p_l1543_5841177602_14
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = local_t2p_l1546_4e29da307b_40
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
                        value_84 = value_80.cells[value_83]
                        value_84 = value_84._value if not value_84._state else value_84.get()
                        value_85 = value_84 < 128.0
                        value_78 = value_85
                    value_86 = value_78
                    if value_78:
                        value_87 = local_t2p_l1543_5841177602_14
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87._value if not value_87._state else value_87.get()
                        value_89 = local_t2p_l1546_4e29da307b_40
                        value_90 = value_89
                        if math.isnan(value_90):
                            value_90 = 0
                        elif math.isinf(value_90):
                            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                        else:
                            value_90 = int(value_90)
                        value_91 = int(value_90) & ((1 << 64) - 1)
                        if value_91 < 0 or value_91 >= len(value_88.cells):
                            raise PortableFault(1, None)
                        value_92 = value_88.cells[value_91]
                        value_92 = value_92._value if not value_92._state else value_92.get()
                        value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, value_92, True)
                        value_94 = value_93 == 0.0
                        value_86 = value_94
                    value_95 = value_86
                    if not value_95:
                        break
                    try:
                        value_96 = local_t2p_l1546_4e29da307b_40
                        value_97 = value_96 + 1.0
                        local_t2p_l1546_4e29da307b_40 = value_97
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
                value_98 = local_t2p_l1541_ba1e5be0e1_4
                value_99 = local_t2p_l1545_5900c977cb_39
                value_100 = local_t2p_l1543_5841177602_14
                value_101 = local_t2p_l1546_4e29da307b_40
                value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_sameTail_180934____d426b36c4b(state, value_98, value_99, value_100, value_101, True)
                if value_102:
                    value_103 = local_t2p_l1547_fc82b9e6d7_41
                    value_104 = value_103
                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_104,))
                    return value_105
                else:
                    pass
                value_106 = local_t2p_l1545_5900c977cb_39
                value_107 = local_t2p_l1541_ba1e5be0e1_4
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = len(value_108.cells)
                value_110 = int(value_109) & ((1 << 64) - 1)
                value_111 = float(value_110)
                value_112 = value_106 < value_111
                value_113 = value_112
                if value_112:
                    value_114 = local_t2p_l1541_ba1e5be0e1_4
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114._value if not value_114._state else value_114.get()
                    value_116 = local_t2p_l1545_5900c977cb_39
                    value_117 = value_116
                    if math.isnan(value_117):
                        value_117 = 0
                    elif math.isinf(value_117):
                        value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                    else:
                        value_117 = int(value_117)
                    value_118 = int(value_117) & ((1 << 64) - 1)
                    if value_118 < 0 or value_118 >= len(value_115.cells):
                        raise PortableFault(1, None)
                    value_119 = value_115.cells[value_118]
                    value_119 = value_119._value if not value_119._state else value_119.get()
                    value_120 = value_119 >= 128.0
                    value_113 = value_120
                value_121 = value_113
                if not value_113:
                    value_122 = local_t2p_l1546_4e29da307b_40
                    value_123 = local_t2p_l1543_5841177602_14
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123._value if not value_123._state else value_123.get()
                    value_125 = len(value_124.cells)
                    value_126 = int(value_125) & ((1 << 64) - 1)
                    value_127 = float(value_126)
                    value_128 = value_122 < value_127
                    value_129 = value_128
                    if value_128:
                        value_130 = local_t2p_l1543_5841177602_14
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130._value if not value_130._state else value_130.get()
                        value_132 = local_t2p_l1546_4e29da307b_40
                        value_133 = value_132
                        if math.isnan(value_133):
                            value_133 = 0
                        elif math.isinf(value_133):
                            value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                        else:
                            value_133 = int(value_133)
                        value_134 = int(value_133) & ((1 << 64) - 1)
                        if value_134 < 0 or value_134 >= len(value_131.cells):
                            raise PortableFault(1, None)
                        value_135 = value_131.cells[value_134]
                        value_135 = value_135._value if not value_135._state else value_135.get()
                        value_136 = value_135 >= 128.0
                        value_129 = value_136
                    value_121 = value_129
                if value_121:
                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: localeCompare beyond ASCII needs ICU collation", True)
                    return value_137
                else:
                    pass
                value_138 = local_t2p_l1545_5900c977cb_39
                value_139 = local_t2p_l1541_ba1e5be0e1_4
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139._value if not value_139._state else value_139.get()
                value_141 = len(value_140.cells)
                value_142 = int(value_141) & ((1 << 64) - 1)
                value_143 = float(value_142)
                value_144 = value_138 == value_143
                if value_144:
                    value_145 = -(1.0)
                    value_146 = value_145
                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                    return value_147
                else:
                    pass
                value_148 = local_t2p_l1546_4e29da307b_40
                value_149 = local_t2p_l1543_5841177602_14
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = len(value_150.cells)
                value_152 = int(value_151) & ((1 << 64) - 1)
                value_153 = float(value_152)
                value_154 = value_148 == value_153
                if value_154:
                    value_155 = 1.0
                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                    return value_156
                else:
                    pass
                value_157 = local_t2p_l1541_ba1e5be0e1_4
                if value_157 is None:
                    raise PortableFault(1, None)
                value_158 = value_157._value if not value_157._state else value_157.get()
                value_159 = local_t2p_l1545_5900c977cb_39
                value_160 = value_159
                if math.isnan(value_160):
                    value_160 = 0
                elif math.isinf(value_160):
                    value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                else:
                    value_160 = int(value_160)
                value_161 = int(value_160) & ((1 << 64) - 1)
                if value_161 < 0 or value_161 >= len(value_158.cells):
                    raise PortableFault(1, None)
                value_162 = value_158.cells[value_161]
                value_162 = value_162._value if not value_162._state else value_162.get()
                value_163 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, value_162, True)
                local_t2p_l1548_6a253081ef_163 = value_163
                value_165 = local_t2p_l1543_5841177602_14
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165._value if not value_165._state else value_165.get()
                value_167 = local_t2p_l1546_4e29da307b_40
                value_168 = value_167
                if math.isnan(value_168):
                    value_168 = 0
                elif math.isinf(value_168):
                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                else:
                    value_168 = int(value_168)
                value_169 = int(value_168) & ((1 << 64) - 1)
                if value_169 < 0 or value_169 >= len(value_166.cells):
                    raise PortableFault(1, None)
                value_170 = value_166.cells[value_169]
                value_170 = value_170._value if not value_170._state else value_170.get()
                value_171 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, value_170, True)
                local_t2p_l1549_3e30524fd5_171 = value_171
                value_173 = local_t2p_l1548_6a253081ef_163
                value_174 = local_t2p_l1549_3e30524fd5_171
                value_175 = value_173 != value_174
                if value_175:
                    value_176 = local_t2p_l1548_6a253081ef_163
                    value_177 = local_t2p_l1549_3e30524fd5_171
                    value_178 = value_176 < value_177
                    if value_178:
                        value_180 = -(1.0)
                        value_179 = value_180
                    else:
                        value_179 = 1.0
                    value_181 = value_179
                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_181,))
                    return value_182
                else:
                    pass
                value_183 = local_t2p_l1547_fc82b9e6d7_41
                value_184 = value_183 == 0.0
                value_185 = value_184
                if value_184:
                    value_186 = local_t2p_l1541_ba1e5be0e1_4
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = local_t2p_l1545_5900c977cb_39
                    value_189 = value_188
                    if math.isnan(value_189):
                        value_189 = 0
                    elif math.isinf(value_189):
                        value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                    else:
                        value_189 = int(value_189)
                    value_190 = int(value_189) & ((1 << 64) - 1)
                    if value_190 < 0 or value_190 >= len(value_187.cells):
                        raise PortableFault(1, None)
                    value_191 = value_187.cells[value_190]
                    value_191 = value_191._value if not value_191._state else value_191.get()
                    value_192 = local_t2p_l1543_5841177602_14
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = local_t2p_l1546_4e29da307b_40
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
                    value_197 = value_193.cells[value_196]
                    value_197 = value_197._value if not value_197._state else value_197.get()
                    value_198 = value_191 != value_197
                    value_185 = value_198
                if value_185:
                    value_199 = local_t2p_l1541_ba1e5be0e1_4
                    if value_199 is None:
                        raise PortableFault(1, None)
                    value_200 = value_199._value if not value_199._state else value_199.get()
                    value_201 = local_t2p_l1545_5900c977cb_39
                    value_202 = value_201
                    if math.isnan(value_202):
                        value_202 = 0
                    elif math.isinf(value_202):
                        value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                    else:
                        value_202 = int(value_202)
                    value_203 = int(value_202) & ((1 << 64) - 1)
                    if value_203 < 0 or value_203 >= len(value_200.cells):
                        raise PortableFault(1, None)
                    value_204 = value_200.cells[value_203]
                    value_204 = value_204._value if not value_204._state else value_204.get()
                    value_205 = local_t2p_l1543_5841177602_14
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205._value if not value_205._state else value_205.get()
                    value_207 = local_t2p_l1546_4e29da307b_40
                    value_208 = value_207
                    if math.isnan(value_208):
                        value_208 = 0
                    elif math.isinf(value_208):
                        value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                    else:
                        value_208 = int(value_208)
                    value_209 = int(value_208) & ((1 << 64) - 1)
                    if value_209 < 0 or value_209 >= len(value_206.cells):
                        raise PortableFault(1, None)
                    value_210 = value_206.cells[value_209]
                    value_210 = value_210._value if not value_210._state else value_210.get()
                    value_211 = value_204 > value_210
                    if value_211:
                        value_213 = -(1.0)
                        value_212 = value_213
                    else:
                        value_212 = 1.0
                    local_t2p_l1547_fc82b9e6d7_41 = value_212
                else:
                    pass
                value_214 = local_t2p_l1545_5900c977cb_39
                value_215 = value_214 + 1.0
                local_t2p_l1545_5900c977cb_39 = value_215
                value_216 = local_t2p_l1546_4e29da307b_40
                value_217 = value_216 + 1.0
                local_t2p_l1546_4e29da307b_40 = value_217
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831 = False
def fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831(state, local_t2p_l1615_5019fb7d16_0, local_t2p_l1616_53e1bde191_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831"
    if not _by_value:
        local_t2p_l1615_5019fb7d16_0 = local_t2p_l1615_5019fb7d16_0._value if not local_t2p_l1615_5019fb7d16_0._state else local_t2p_l1615_5019fb7d16_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831 = True
    try:
        value_3 = local_t2p_l1615_5019fb7d16_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_3, "toUpperCase", True, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b = False
def fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b(state, local_t2p_l1617_f1611a09e7_0, local_t2p_l1618_0b7ee226e5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b"
    if not _by_value:
        local_t2p_l1617_f1611a09e7_0 = local_t2p_l1617_f1611a09e7_0._value if not local_t2p_l1617_f1611a09e7_0._state else local_t2p_l1617_f1611a09e7_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b = True
    try:
        value_3 = local_t2p_l1617_f1611a09e7_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_3, "toLowerCase", False, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576 = False
def fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576(state, local_t2p_l1677_ab66f141b7_0, local_t2p_l1678_c6eacc41ab_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576"
    if not _by_value:
        local_t2p_l1677_ab66f141b7_0 = local_t2p_l1677_ab66f141b7_0._value if not local_t2p_l1677_ab66f141b7_0._state else local_t2p_l1677_ab66f141b7_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1677_ab66f141b7_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1679_46fe852cfd_8 = _Cell(value_8)
        value_10 = local_t2p_l1679_46fe852cfd_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l1680_abe991f14e_12 = value_12
        value_14 = local_t2p_l1680_abe991f14e_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "length", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l1681_d4ba3146b3_16 = value_16
        value_18 = local_t2p_l1681_d4ba3146b3_16
        value_19 = value_18 < 0.0
        if value_19:
            local_t2p_l1681_d4ba3146b3_16 = 0.0
        else:
            pass
        value_20 = local_t2p_l1681_d4ba3146b3_16
        value_21 = value_20 > 9007199254740991.0
        if value_21:
            local_t2p_l1681_d4ba3146b3_16 = 9007199254740991.0
        else:
            pass
        local_t2p_l1682_9317f877b3_21 = 0.0
        while True:
            value_23 = local_t2p_l1682_9317f877b3_21
            value_24 = local_t2p_l1681_d4ba3146b3_16
            value_25 = local_t2p_l1682_9317f877b3_21
            value_26 = value_24 - value_25
            value_27 = value_26 - 1.0
            value_28 = value_23 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l1681_d4ba3146b3_16
                value_31 = local_t2p_l1682_9317f877b3_21
                value_32 = value_30 - value_31
                value_33 = value_32 - 1.0
                local_t2p_l1683_417405a233_33 = value_33
                value_35 = local_t2p_l1683_417405a233_33
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = "0"
                else:
                    value_38 = local_t2p_l1683_417405a233_33
                    value_39 = _t2p_float_text(value_38, 64, "Decimal")
                    value_37 = value_39
                value_40 = value_37
                value_41 = "" + value_40
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                local_t2p_l1684_164d789558_43 = value_43
                value_45 = local_t2p_l1682_9317f877b3_21
                local_t2p_l1685_791d5f4095_45 = value_45
                value_47 = local_t2p_l1685_791d5f4095_45
                value_48 = value_47 == 0.0
                if value_48:
                    value_49 = "0"
                else:
                    value_50 = local_t2p_l1685_791d5f4095_45
                    value_51 = _t2p_float_text(value_50, 64, "Decimal")
                    value_49 = value_51
                value_52 = value_49
                value_53 = "" + value_52
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                local_t2p_l1686_fc54688f4c_55 = value_55
                value_57 = local_t2p_l1680_abe991f14e_12
                value_58 = local_t2p_l1686_fc54688f4c_55
                value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_57, value_58, True)
                local_t2p_l1687_333aa36c35_59 = value_59
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l1688_0a5879c86c_61 = _Cell(value_61)
                value_63 = local_t2p_l1687_333aa36c35_59
                if value_63:
                    value_64 = local_t2p_l1680_abe991f14e_12
                    value_65 = local_t2p_l1686_fc54688f4c_55
                    value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
                    local_t2p_l1688_0a5879c86c_61._value = value_66
                    local_t2p_l1688_0a5879c86c_61._state = 0
                else:
                    pass
                value_67 = local_t2p_l1680_abe991f14e_12
                value_68 = local_t2p_l1684_164d789558_43
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_67, value_68, True)
                local_t2p_l1689_c3f853fbdd_69 = value_69
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l1690_235914cbbd_71 = _Cell(value_71)
                value_73 = local_t2p_l1689_c3f853fbdd_69
                if value_73:
                    value_74 = local_t2p_l1680_abe991f14e_12
                    value_75 = local_t2p_l1684_164d789558_43
                    value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
                    local_t2p_l1690_235914cbbd_71._value = value_76
                    local_t2p_l1690_235914cbbd_71._state = 0
                else:
                    pass
                value_77 = local_t2p_l1687_333aa36c35_59
                value_78 = value_77
                if value_77:
                    value_79 = local_t2p_l1689_c3f853fbdd_69
                    value_78 = value_79
                if value_78:
                    value_80 = local_t2p_l1680_abe991f14e_12
                    value_81 = local_t2p_l1686_fc54688f4c_55
                    value_82 = local_t2p_l1690_235914cbbd_71._value if not local_t2p_l1690_235914cbbd_71._state else local_t2p_l1690_235914cbbd_71.get()
                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_80, value_81, value_82, True, True)
                    value_84 = local_t2p_l1680_abe991f14e_12
                    value_85 = local_t2p_l1684_164d789558_43
                    value_86 = local_t2p_l1688_0a5879c86c_61._value if not local_t2p_l1688_0a5879c86c_61._state else local_t2p_l1688_0a5879c86c_61.get()
                    value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_84, value_85, value_86, True, True)
                else:
                    value_88 = local_t2p_l1689_c3f853fbdd_69
                    if value_88:
                        value_89 = local_t2p_l1680_abe991f14e_12
                        value_90 = local_t2p_l1686_fc54688f4c_55
                        value_91 = local_t2p_l1690_235914cbbd_71._value if not local_t2p_l1690_235914cbbd_71._state else local_t2p_l1690_235914cbbd_71.get()
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_89, value_90, value_91, True, True)
                        value_93 = local_t2p_l1680_abe991f14e_12
                        value_94 = local_t2p_l1684_164d789558_43
                        value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_93, value_94, True, True)
                    else:
                        value_96 = local_t2p_l1687_333aa36c35_59
                        if value_96:
                            value_97 = local_t2p_l1680_abe991f14e_12
                            value_98 = local_t2p_l1686_fc54688f4c_55
                            value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_97, value_98, True, True)
                            value_100 = local_t2p_l1680_abe991f14e_12
                            value_101 = local_t2p_l1684_164d789558_43
                            value_102 = local_t2p_l1688_0a5879c86c_61._value if not local_t2p_l1688_0a5879c86c_61._state else local_t2p_l1688_0a5879c86c_61.get()
                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_100, value_101, value_102, True, True)
                        else:
                            pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_104 = local_t2p_l1682_9317f877b3_21
                value_105 = value_104 + 1.0
                local_t2p_l1682_9317f877b3_21 = value_105
            except _Continue:
                continue
            except _Break:
                break
        value_106 = local_t2p_l1680_abe991f14e_12
        return value_106
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633 = False
def fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633(state, local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633"
    if not _by_value:
        local_t2p_l1721_2091e83c55_0 = local_t2p_l1721_2091e83c55_0._value if not local_t2p_l1721_2091e83c55_0._state else local_t2p_l1721_2091e83c55_0.get()
        local_t2p_l1722_6f7e1af8a8_1 = local_t2p_l1722_6f7e1af8a8_1._value if not local_t2p_l1722_6f7e1af8a8_1._state else local_t2p_l1722_6f7e1af8a8_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633 = True
    try:
        value_3 = local_t2p_l1721_2091e83c55_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1723_8c3b309948_4 = value_4
        value_6 = local_t2p_l1722_6f7e1af8a8_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1724_6f8d172757_7 = value_7
        value_9 = local_t2p_l1724_6f8d172757_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1722_6f7e1af8a8_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1725_8f6917fb6b_12 = value_12
        value_14 = local_t2p_l1721_2091e83c55_0
        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_14, 0.0, True)
        local_t2p_l1726_00abcf0e1f_15 = value_15
        local_t2p_l1727_5c9ab8bba3_16 = 0.0
        local_t2p_l1728_bc9a76fea5_17 = 0.0
        while True:
            value_19 = local_t2p_l1728_bc9a76fea5_17
            value_20 = local_t2p_l1723_8c3b309948_4
            value_21 = value_19 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l1728_bc9a76fea5_17
                local_t2p_l1729_d5fb8267a7_23 = value_23
                value_25 = local_t2p_l1729_d5fb8267a7_23
                value_26 = value_25 == 0.0
                if value_26:
                    value_27 = "0"
                else:
                    value_28 = local_t2p_l1729_d5fb8267a7_23
                    value_29 = _t2p_float_text(value_28, 64, "Decimal")
                    value_27 = value_29
                value_30 = value_27
                value_31 = "" + value_30
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                local_t2p_l1730_05bb28ad5a_33 = value_33
                value_35 = local_t2p_l1721_2091e83c55_0
                value_36 = local_t2p_l1730_05bb28ad5a_33
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_35, value_36, True)
                if value_37:
                    value_38 = local_t2p_l1721_2091e83c55_0
                    value_39 = local_t2p_l1730_05bb28ad5a_33
                    value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
                    local_t2p_l1731_c24e0893ea_40 = value_40
                    value_42 = local_t2p_l1724_6f8d172757_7
                    value_43 = local_t2p_l1725_8f6917fb6b_12
                    value_44 = local_t2p_l1731_c24e0893ea_40
                    value_45 = _Cell(value_44)
                    value_46 = local_t2p_l1728_bc9a76fea5_17
                    value_47 = value_46
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                    value_49 = _Cell(value_48)
                    value_50 = local_t2p_l1721_2091e83c55_0
                    value_51 = _Cell(value_50)
                    value_52 = _Vector([value_45, value_49, value_51], 3)
                    local_t2p_l1732_87c7f8248c_52 = _Cell(value_52)
                    value_54 = local_t2p_l1732_87c7f8248c_52
                    value_55 = value_54
                    value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_42, value_43, value_55, True)
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
                    if value_57:
                        value_58 = local_t2p_l1726_00abcf0e1f_15
                        value_59 = local_t2p_l1727_5c9ab8bba3_16
                        local_t2p_l1733_9f592727ef_59 = value_59
                        value_61 = local_t2p_l1733_9f592727ef_59
                        value_62 = value_61 == 0.0
                        if value_62:
                            value_63 = "0"
                        else:
                            value_64 = local_t2p_l1733_9f592727ef_59
                            value_65 = _t2p_float_text(value_64, 64, "Decimal")
                            value_63 = value_65
                        value_66 = value_63
                        value_67 = "" + value_66
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        value_70 = local_t2p_l1731_c24e0893ea_40
                        value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_58, value_69, value_70, True)
                        value_72 = local_t2p_l1727_5c9ab8bba3_16
                        value_73 = value_72 + 1.0
                        local_t2p_l1727_5c9ab8bba3_16 = value_73
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l1728_bc9a76fea5_17
                value_75 = value_74 + 1.0
                local_t2p_l1728_bc9a76fea5_17 = value_75
            except _Continue:
                continue
            except _Break:
                break
        value_76 = local_t2p_l1726_00abcf0e1f_15
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42 = False
def fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42(state, local_t2p_l1845_fb27d92f6e_0, local_t2p_l1846_c34a4e86d0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42"
    if not _by_value:
        local_t2p_l1845_fb27d92f6e_0 = local_t2p_l1845_fb27d92f6e_0._value if not local_t2p_l1845_fb27d92f6e_0._state else local_t2p_l1845_fb27d92f6e_0.get()
        local_t2p_l1846_c34a4e86d0_1 = local_t2p_l1846_c34a4e86d0_1._value if not local_t2p_l1846_c34a4e86d0_1._state else local_t2p_l1846_c34a4e86d0_1.get()
    global _linked_fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1845_fb27d92f6e_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1847_695a0eb042_8 = _Cell(value_8)
        value_10 = local_t2p_l1847_695a0eb042_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l1848_9e43fe2c72_12 = value_12
        value_14 = local_t2p_l1848_9e43fe2c72_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "length", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l1849_0bfb7e6490_16 = value_16
        value_18 = local_t2p_l1849_0bfb7e6490_16
        value_19 = value_18 < 0.0
        if value_19:
            local_t2p_l1849_0bfb7e6490_16 = 0.0
        else:
            pass
        value_20 = local_t2p_l1849_0bfb7e6490_16
        value_21 = value_20 > 9007199254740991.0
        if value_21:
            local_t2p_l1849_0bfb7e6490_16 = 9007199254740991.0
        else:
            pass
        value_22 = local_t2p_l1846_c34a4e86d0_1
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 0.0, True)
        value_24 = local_t2p_l1849_0bfb7e6490_16
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_23, value_24, 0.0, True)
        local_t2p_l1850_2aec6ece6e_25 = value_25
        value_27 = local_t2p_l1846_c34a4e86d0_1
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 1.0, True)
        value_29 = local_t2p_l1849_0bfb7e6490_16
        value_30 = local_t2p_l1849_0bfb7e6490_16
        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_28, value_29, value_30, True)
        local_t2p_l1851_a3abf82a2e_31 = value_31
        value_33 = local_t2p_l1848_9e43fe2c72_12
        value_34 = local_t2p_l1851_a3abf82a2e_31
        value_35 = local_t2p_l1850_2aec6ece6e_25
        value_36 = value_34 > value_35
        if value_36:
            value_38 = local_t2p_l1851_a3abf82a2e_31
            value_39 = local_t2p_l1850_2aec6ece6e_25
            value_40 = value_38 - value_39
            value_37 = value_40
        else:
            value_37 = 0.0
        value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_33, value_37, True)
        local_t2p_l1852_16a853ecf2_41 = value_41
        local_t2p_l1853_8f5ffdd6e7_42 = 0.0
        value_44 = local_t2p_l1850_2aec6ece6e_25
        local_t2p_l1854_9627dafb4c_44 = value_44
        while True:
            value_46 = local_t2p_l1854_9627dafb4c_44
            value_47 = local_t2p_l1851_a3abf82a2e_31
            value_48 = value_46 < value_47
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l1854_9627dafb4c_44
                local_t2p_l1855_109a78123b_50 = value_50
                value_52 = local_t2p_l1855_109a78123b_50
                value_53 = value_52 == 0.0
                if value_53:
                    value_54 = "0"
                else:
                    value_55 = local_t2p_l1855_109a78123b_50
                    value_56 = _t2p_float_text(value_55, 64, "Decimal")
                    value_54 = value_56
                value_57 = value_54
                value_58 = "" + value_57
                value_59 = value_58
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                local_t2p_l1856_7b4f91d086_60 = value_60
                value_62 = local_t2p_l1848_9e43fe2c72_12
                value_63 = local_t2p_l1856_7b4f91d086_60
                value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_62, value_63, True)
                if value_64:
                    value_65 = local_t2p_l1852_16a853ecf2_41
                    value_66 = local_t2p_l1853_8f5ffdd6e7_42
                    local_t2p_l1857_e754516cbe_66 = value_66
                    value_68 = local_t2p_l1857_e754516cbe_66
                    value_69 = value_68 == 0.0
                    if value_69:
                        value_70 = "0"
                    else:
                        value_71 = local_t2p_l1857_e754516cbe_66
                        value_72 = _t2p_float_text(value_71, 64, "Decimal")
                        value_70 = value_72
                    value_73 = value_70
                    value_74 = "" + value_73
                    value_75 = value_74
                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                    value_77 = local_t2p_l1848_9e43fe2c72_12
                    value_78 = local_t2p_l1856_7b4f91d086_60
                    value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_77, value_78, True)
                    value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_65, value_76, value_79, True)
                else:
                    value_81 = local_t2p_l1852_16a853ecf2_41
                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_81, True)
                value_83 = local_t2p_l1853_8f5ffdd6e7_42
                value_84 = value_83 + 1.0
                local_t2p_l1853_8f5ffdd6e7_42 = value_84
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l1854_9627dafb4c_44
                value_86 = value_85 + 1.0
                local_t2p_l1854_9627dafb4c_44 = value_86
            except _Continue:
                continue
            except _Break:
                break
        value_87 = local_t2p_l1852_16a853ecf2_41
        value_88 = local_t2p_l1853_8f5ffdd6e7_42
        value_89 = value_88
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_87, "length", value_90, True)
        value_92 = local_t2p_l1852_16a853ecf2_41
        return value_92
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97 = False
def fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, local_t2p_l2174_e12d54565e_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97"
    if not _by_value:
        local_t2p_l2174_e12d54565e_0 = local_t2p_l2174_e12d54565e_0._value if not local_t2p_l2174_e12d54565e_0._state else local_t2p_l2174_e12d54565e_0.get()
    global _linked_fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97 = True
    try:
        value_2 = local_t2p_l2174_e12d54565e_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l2174_e12d54565e_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
        value_10 = value_9 == 1
        if value_10:
            value_11 = local_t2p_l2174_e12d54565e_0
            value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_11, "isExtensible", True)
            local_t2p_l2175_b072bcca05_12 = value_12
            value_14 = local_t2p_l2175_b072bcca05_12
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            local_t2p_l2176_62e1e9d264_16 = value_16
            value_18 = local_t2p_l2175_b072bcca05_12
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
            local_t2p_l2177_1529e6bfb8_20 = value_20
            value_22 = local_t2p_l2177_1529e6bfb8_20
            value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, "isExtensible", True)
            local_t2p_l2178_38b58ab1e0_23 = value_23
            value_25 = local_t2p_l2178_38b58ab1e0_23
            value_26 = value_25.tag
            value_27 = value_26 == 0
            if value_27:
                value_28 = local_t2p_l2176_62e1e9d264_16
                value_29 = fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_28, True)
                return value_29
            else:
                pass
            value_30 = local_t2p_l2178_38b58ab1e0_23
            value_31 = local_t2p_l2177_1529e6bfb8_20
            value_32 = local_t2p_l2176_62e1e9d264_16
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_33], 1)
            local_t2p_l2179_f924bfa8a1_34 = _Cell(value_34)
            value_36 = local_t2p_l2179_f924bfa8a1_34
            value_37 = value_36
            value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_30, value_31, value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            local_t2p_l2180_de97ee5f90_39 = value_39
            value_41 = local_t2p_l2176_62e1e9d264_16
            value_42 = fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_41, True)
            local_t2p_l2181_74553be107_42 = value_42
            value_44 = local_t2p_l2180_de97ee5f90_39
            value_45 = local_t2p_l2181_74553be107_42
            value_46 = value_44 != value_45
            if value_46:
                value_47 = local_t2p_l2181_74553be107_42
                if value_47:
                    value_48 = "true"
                else:
                    value_48 = "false"
                value_49 = "'isExtensible' on proxy: trap result does not reflect extensibility of proxy target (which is '" + value_48
                value_50 = value_49 + "')"
                value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_50, True)
            else:
                pass
            value_52 = local_t2p_l2180_de97ee5f90_39
            return value_52
        else:
            pass
        value_53 = local_t2p_l2174_e12d54565e_0
        if value_53.tag != 7:
            raise PortableFault(1, None)
        value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[9].get() if value_55._addressed & (1 << 9) else value_55._fields[9])
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff = False
def fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff(state, local_t2p_l2228_f8682416b5_0, local_t2p_l2229_0b4e5c2943_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff"
    if not _by_value:
        local_t2p_l2229_0b4e5c2943_1 = local_t2p_l2229_0b4e5c2943_1._value if not local_t2p_l2229_0b4e5c2943_1._state else local_t2p_l2229_0b4e5c2943_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectDelete_246340____7a7de4e4ff = True
    try:
        value_3 = local_t2p_l2229_0b4e5c2943_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2230_93866a0b9b_4 = value_4
        value_6 = local_t2p_l2230_93866a0b9b_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.deleteProperty called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2230_93866a0b9b_4
        value_11 = local_t2p_l2229_0b4e5c2943_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_12, True)
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_10, value_13, False, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5 = False
def fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5(state, local_t2p_l2275_b868aa19b7_0, local_t2p_l2276_d5d6ecaea4_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5"
    if not _by_value:
        local_t2p_l2275_b868aa19b7_0 = local_t2p_l2275_b868aa19b7_0._value if not local_t2p_l2275_b868aa19b7_0._state else local_t2p_l2275_b868aa19b7_0.get()
        local_t2p_l2276_d5d6ecaea4_1 = local_t2p_l2276_d5d6ecaea4_1._value if not local_t2p_l2276_d5d6ecaea4_1._state else local_t2p_l2276_d5d6ecaea4_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5 = True
    try:
        value_3 = local_t2p_l2275_b868aa19b7_0
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_3, "has", True)
        local_t2p_l2277_ea4ee45495_4 = value_4
        value_6 = local_t2p_l2277_ea4ee45495_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l2278_1ac2de322d_8 = value_8
        value_10 = local_t2p_l2277_ea4ee45495_4
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        local_t2p_l2279_cf686790b4_12 = value_12
        value_14 = local_t2p_l2279_cf686790b4_12
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_14, "has", True)
        local_t2p_l2280_3e4f9a1b51_15 = value_15
        value_17 = local_t2p_l2280_3e4f9a1b51_15
        value_18 = value_17.tag
        value_19 = value_18 == 0
        if value_19:
            value_20 = local_t2p_l2278_1ac2de322d_8
            value_21 = local_t2p_l2276_d5d6ecaea4_1
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_20, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l2280_3e4f9a1b51_15
        value_24 = local_t2p_l2279_cf686790b4_12
        value_25 = local_t2p_l2278_1ac2de322d_8
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2276_d5d6ecaea4_1
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_26, value_28], 2)
        local_t2p_l2281_1e151c0f9a_29 = _Cell(value_29)
        value_31 = local_t2p_l2281_1e151c0f9a_29
        value_32 = value_31
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_24, value_32, True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            return True
        else:
            pass
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l2278_1ac2de322d_8
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l2276_d5d6ecaea4_1
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_38, value_40], 2)
        local_t2p_l2282_669bd9c4bd_41 = _Cell(value_41)
        value_43 = local_t2p_l2282_669bd9c4bd_41
        value_44 = value_43
        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_36, value_44, True)
        local_t2p_l2283_2dbf54724d_45 = value_45
        value_47 = local_t2p_l2283_2dbf54724d_45
        value_48 = value_47.tag
        value_49 = value_48 != 0
        if value_49:
            value_50 = local_t2p_l2283_2dbf54724d_45
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "configurable", True)
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
            value_53 = not (value_52)
            if value_53:
                value_54 = local_t2p_l2276_d5d6ecaea4_1
                value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_54, True)
                value_56 = "'has' on proxy: trap returned falsish for property '" + value_55
                value_57 = value_56 + "' which exists in the proxy target as non-configurable"
                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_57, True)
            else:
                pass
            value_59 = local_t2p_l2278_1ac2de322d_8
            value_60 = fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_59, True)
            value_61 = not (value_60)
            if value_61:
                value_62 = local_t2p_l2276_d5d6ecaea4_1
                value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_62, True)
                value_64 = "'has' on proxy: trap returned falsish for property '" + value_63
                value_65 = value_64 + "' but the proxy target is not extensible"
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_65, True)
            else:
                pass
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d = False
def fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d(state, local_t2p_l2417_81cac4db57_0, local_t2p_l2418_b1236133c1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d"
    if not _by_value:
        local_t2p_l2418_b1236133c1_1 = local_t2p_l2418_b1236133c1_1._value if not local_t2p_l2418_b1236133c1_1._state else local_t2p_l2418_b1236133c1_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d = True
    try:
        value_3 = local_t2p_l2418_b1236133c1_1
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b = False
def fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get __proto__", 0.0, value_3, True)
        def value_5():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3), (state, ))
        value_6 = value_5()
        value_7 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "set __proto__", 1.0, value_6, True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "__proto__", value_4, value_7, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc = False
def fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274448____ece81358bc = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringStartsWith_168776___b86321993d), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "startsWith", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274914____15bd270517 = False
def fn_t2p_rt_core_ts_t2p_top_274914____15bd270517(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274914____15bd270517"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274914____15bd270517, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274914____15bd270517:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274914____15bd270517 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "trimRight", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7 = False
def fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7(state, local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7"
    if not _by_value:
        local_t2p_l2484_685fbd6362_0 = local_t2p_l2484_685fbd6362_0._value if not local_t2p_l2484_685fbd6362_0._state else local_t2p_l2484_685fbd6362_0.get()
    global _linked_fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7 = True
    try:
        value_3 = local_t2p_l2484_685fbd6362_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_3, "String", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7 = False
def fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7"
    global _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_eb829ee37b31.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707), (state, ))
        value_3 = value_2()
        value_4 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "propertyIsEnumerable", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "propertyIsEnumerable", value_4, False, True, True, True)
        def value_6():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_6()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789), (state, ))
        value_7 = value_6()
        value_8 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "values", 0.0, value_7, True)
        local_t2p_l2490_26289bbcad_8 = value_8
        value_10 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = local_t2p_l2490_26289bbcad_8
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_10, "values", value_11, False, True, True, True)
        value_13 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_13 = value_13._value if not value_13._state else value_13.get()
        def value_14():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_14()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayKeys_278018____98d3182713), (state, ))
        value_15 = value_14()
        value_16 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "keys", 0.0, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_13, "keys", value_16, False, True, True, True)
        value_18 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_18 = value_18._value if not value_18._state else value_18.get()
        def value_19():
            def invoke(argument0, argument1):
                return unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_19()
            return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayEntries_278172____a736349e5b), (state, ))
        value_20 = value_19()
        value_21 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "entries", 0.0, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, "entries", value_21, False, True, True, True)
        value_23 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        value_25 = local_t2p_l2490_26289bbcad_8
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_23, value_24, value_25, False, True, True, True)
        value_27 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        def value_29():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_29()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2), (state, ))
        value_30 = value_29()
        value_31 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.iterator]", 0.0, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_27, value_28, value_31, False, True, True, True)
        value_33 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        def value_35():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_35()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88), (state, ))
        value_36 = value_35()
        value_37 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.iterator]", 0.0, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_33, value_34, value_37, False, True, True, True)
        value_39 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "hasInstance", True)
        def value_41():
            def invoke(argument0, argument1):
                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_41()
            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e), (state, ))
        value_42 = value_41()
        value_43 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.hasInstance]", 1.0, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_39, value_40, value_43, False, False, False, True)
        value_45 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8
        value_45 = value_45._value if not value_45._state else value_45.get()
        def value_46():
            def invoke(argument0, argument1):
                return unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_46()
            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee), (state, ))
        value_47 = value_46()
        value_48 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_47, True)
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, "next", value_48, False, True, True, True)
        value_50 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90
        value_50 = value_50._value if not value_50._state else value_50.get()
        def value_51():
            def invoke(argument0, argument1):
                return fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_51()
            return _Function(fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringIteratorNext_281907_a9415240f7), (state, ))
        value_52 = value_51()
        value_53 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_52, True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_50, "next", value_53, False, True, True, True)
        value_55 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1
        value_55 = value_55._value if not value_55._state else value_55.get()
        def value_56():
            def invoke(argument0, argument1):
                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_56()
            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56), (state, ))
        value_57 = value_56()
        value_58 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_57, True)
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_55, "next", value_58, False, True, True, True)
        value_60 = state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e
        value_60 = value_60._value if not value_60._state else value_60.get()
        def value_61():
            def invoke(argument0, argument1):
                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_61()
            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b), (state, ))
        value_62 = value_61()
        value_63 = fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_62, True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_60, "next", value_63, False, True, True, True)
        value_65 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_65, "ArrayIterator.prototype", True)
        value_67 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_67, "StringIterator.prototype", True)
        value_69 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_69, "MapIterator.prototype", True)
        value_71 = state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_71, "SetIterator.prototype", True)
        value_73 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_73, "Iterator.prototype", True)
        value_75 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_75, "AsyncFunction.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9 = False
def fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9(state, local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9"
    if not _by_value:
        local_t2p_l2709_eb56a9f3e5_0 = local_t2p_l2709_eb56a9f3e5_0._value if not local_t2p_l2709_eb56a9f3e5_0._state else local_t2p_l2709_eb56a9f3e5_0.get()
        local_t2p_l2710_67b7d7cf94_1 = local_t2p_l2710_67b7d7cf94_1._value if not local_t2p_l2710_67b7d7cf94_1._state else local_t2p_l2710_67b7d7cf94_1.get()
    global _linked_fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9 = True
    try:
        value_3 = local_t2p_l2709_eb56a9f3e5_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "delete", True)
        value_5 = local_t2p_l2710_67b7d7cf94_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49 = False
def fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, local_t2p_l2789_79f1c14a75_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49"
    if not _by_value:
        local_t2p_l2789_79f1c14a75_0 = local_t2p_l2789_79f1c14a75_0._value if not local_t2p_l2789_79f1c14a75_0._state else local_t2p_l2789_79f1c14a75_0.get()
    global _linked_fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49 = True
    try:
        value_2 = local_t2p_l2789_79f1c14a75_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        if value_4:
            value_5 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
            value_5 = value_5._value if not value_5._state else value_5.get()
            value_6 = value_5
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
            return value_7
        else:
            pass
        value_8 = local_t2p_l2789_79f1c14a75_0
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = local_t2p_l2789_79f1c14a75_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959 = False
def fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959(state, local_t2p_l2862_12b3516db0_0, local_t2p_l2863_f6417a77c1_1, local_t2p_l2864_eb82e885b4_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959"
    if not _by_value:
        local_t2p_l2862_12b3516db0_0 = local_t2p_l2862_12b3516db0_0._value if not local_t2p_l2862_12b3516db0_0._state else local_t2p_l2862_12b3516db0_0.get()
        local_t2p_l2863_f6417a77c1_1 = local_t2p_l2863_f6417a77c1_1._value if not local_t2p_l2863_f6417a77c1_1._state else local_t2p_l2863_f6417a77c1_1.get()
        local_t2p_l2864_eb82e885b4_2 = local_t2p_l2864_eb82e885b4_2._value if not local_t2p_l2864_eb82e885b4_2._state else local_t2p_l2864_eb82e885b4_2.get()
    global _linked_fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959 = True
    try:
        value_4 = local_t2p_l2862_12b3516db0_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l2862_12b3516db0_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 != 33
            value_7 = value_13
        if value_7:
            value_14 = local_t2p_l2864_eb82e885b4_2
            return value_14
        else:
            pass
        value_15 = local_t2p_l2862_12b3516db0_0
        if value_15.tag != 7:
            raise PortableFault(1, None)
        value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
        if value_18.tag != 33:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        value_20 = local_t2p_l2863_f6417a77c1_1
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_19, value_20, True)
        local_t2p_l2865_2f44a2d4a9_21 = value_21
        value_23 = local_t2p_l2865_2f44a2d4a9_21
        value_24 = -(2.0)
        value_25 = value_23 == value_24
        if value_25:
            value_27 = local_t2p_l2864_eb82e885b4_2
            value_26 = value_27
        else:
            value_28 = local_t2p_l2865_2f44a2d4a9_21
            value_29 = value_28 >= 0.0
            value_26 = value_29
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b = False
def fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b(state, local_t2p_l2877_b1b7ff14a7_0, local_t2p_l2878_02cfe5e390_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b"
    if not _by_value:
        local_t2p_l2877_b1b7ff14a7_0 = local_t2p_l2877_b1b7ff14a7_0._value if not local_t2p_l2877_b1b7ff14a7_0._state else local_t2p_l2877_b1b7ff14a7_0.get()
        local_t2p_l2878_02cfe5e390_1 = local_t2p_l2878_02cfe5e390_1._value if not local_t2p_l2878_02cfe5e390_1._state else local_t2p_l2878_02cfe5e390_1.get()
    global _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b, unit_7b3fe7ddb961, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_118fc88b7b = True
    try:
        value_3 = local_t2p_l2877_b1b7ff14a7_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l2878_02cfe5e390_1
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_5, True)
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_4, value_6, True, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57 = False
def fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, local_t2p_l2963_2048be8036_0, local_t2p_l2964_14861fe307_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57"
    if not _by_value:
        local_t2p_l2964_14861fe307_1 = local_t2p_l2964_14861fe307_1._value if not local_t2p_l2964_14861fe307_1._state else local_t2p_l2964_14861fe307_1.get()
    global _linked_fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57 = True
    try:
        value_3 = local_t2p_l2964_14861fe307_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2965_732eec0d1f_4 = value_4
        value_6 = local_t2p_l2965_732eec0d1f_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Object.defineProperty called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2964_14861fe307_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_11, True)
        local_t2p_l2966_87a1a1fcc1_12 = value_12
        value_14 = local_t2p_l2965_732eec0d1f_4
        value_15 = local_t2p_l2966_87a1a1fcc1_12
        value_16 = local_t2p_l2964_14861fe307_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_14, value_15, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c = False
def fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, local_t2p_l2999_1add79faf1_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c"
    if not _by_value:
        local_t2p_l2999_1add79faf1_0 = local_t2p_l2999_1add79faf1_0._value if not local_t2p_l2999_1add79faf1_0._state else local_t2p_l2999_1add79faf1_0.get()
    global _linked_fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c = True
    try:
        value_2 = local_t2p_l2999_1add79faf1_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l2999_1add79faf1_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l3000_0369104f6f_9 = value_9
            value_11 = local_t2p_l3000_0369104f6f_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 32
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l3000_0369104f6f_9
                if value_15.tag != 32:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[2] if type(value_15._payload) is tuple else value_15._payload[2].get())
                value_14 = value_16
            if value_14:
                value_17 = local_t2p_l2999_1add79faf1_0
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_17, True, True)
                return value_18
            else:
                pass
        else:
            pass
        value_19 = local_t2p_l2999_1add79faf1_0
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_19, False, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d = False
def fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d(state, local_t2p_l3132_f69f176201_0, local_t2p_l3133_a75fd1c092_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d"
    if not _by_value:
        local_t2p_l3132_f69f176201_0 = local_t2p_l3132_f69f176201_0._value if not local_t2p_l3132_f69f176201_0._state else local_t2p_l3132_f69f176201_0.get()
        local_t2p_l3133_a75fd1c092_1 = local_t2p_l3133_a75fd1c092_1._value if not local_t2p_l3133_a75fd1c092_1._state else local_t2p_l3133_a75fd1c092_1.get()
    global _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsPrepareReadKey_358610___cb134fe77d = True
    try:
        value_3 = local_t2p_l3132_f69f176201_0
        value_4 = local_t2p_l3133_a75fd1c092_1
        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, value_3, value_4, True, True)
        value_6 = local_t2p_l3133_a75fd1c092_1
        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToPropertyKey_359832____9c81d3f476(state, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1 = False
def fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1(state, local_t2p_l3136_f0667162d2_0, local_t2p_l3137_373920fb86_1, local_t2p_l3138_40c572acc3_2, local_t2p_l3139_1c128a7f5b_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1"
    if not _by_value:
        local_t2p_l3136_f0667162d2_0 = local_t2p_l3136_f0667162d2_0._value if not local_t2p_l3136_f0667162d2_0._state else local_t2p_l3136_f0667162d2_0.get()
        local_t2p_l3137_373920fb86_1 = local_t2p_l3137_373920fb86_1._value if not local_t2p_l3137_373920fb86_1._state else local_t2p_l3137_373920fb86_1.get()
        local_t2p_l3138_40c572acc3_2 = local_t2p_l3138_40c572acc3_2._value if not local_t2p_l3138_40c572acc3_2._state else local_t2p_l3138_40c572acc3_2.get()
        local_t2p_l3139_1c128a7f5b_3 = local_t2p_l3139_1c128a7f5b_3._value if not local_t2p_l3139_1c128a7f5b_3._state else local_t2p_l3139_1c128a7f5b_3.get()
    global _linked_fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsUpdateKey_359183____71e96a4ca1 = True
    try:
        value_5 = local_t2p_l3136_f0667162d2_0
        value_6 = local_t2p_l3137_373920fb86_1
        value_7 = local_t2p_l3138_40c572acc3_2
        value_8 = local_t2p_l3139_1c128a7f5b_3
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUpdateKeyMode_359356____134833bd6c(state, value_5, value_6, value_7, value_8, True, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc = False
def fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, local_t2p_l3539_4b049d8197_0, local_t2p_l3540_d838e5a9ca_1, local_t2p_l3541_d0822df176_2, local_t2p_l3542_fcfa1af462_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc"
    if not _by_value:
        local_t2p_l3539_4b049d8197_0 = local_t2p_l3539_4b049d8197_0._value if not local_t2p_l3539_4b049d8197_0._state else local_t2p_l3539_4b049d8197_0.get()
        local_t2p_l3540_d838e5a9ca_1 = local_t2p_l3540_d838e5a9ca_1._value if not local_t2p_l3540_d838e5a9ca_1._state else local_t2p_l3540_d838e5a9ca_1.get()
        local_t2p_l3541_d0822df176_2 = local_t2p_l3541_d0822df176_2._value if not local_t2p_l3541_d0822df176_2._state else local_t2p_l3541_d0822df176_2.get()
        local_t2p_l3542_fcfa1af462_3 = local_t2p_l3542_fcfa1af462_3._value if not local_t2p_l3542_fcfa1af462_3._state else local_t2p_l3542_fcfa1af462_3.get()
    global _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc = True
    try:
        value_5 = local_t2p_l3540_d838e5a9ca_1
        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_5, True)
        local_t2p_l3543_ede67e72dd_6 = value_6
        local_t2p_l3544_2be246cb3f_7 = 0.0
        while True:
            value_9 = local_t2p_l3544_2be246cb3f_7
            value_10 = local_t2p_l3543_ede67e72dd_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                local_t2p_l3545_d4b5320335_16 = False
                local_t2p_l3546_2874e08891_17 = 0.0
                while True:
                    value_19 = local_t2p_l3546_2874e08891_17
                    value_20 = local_t2p_l3541_d0822df176_2
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 < value_24
                    value_26 = value_25
                    if not value_26:
                        break
                    try:
                        value_27 = local_t2p_l3541_d0822df176_2
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = local_t2p_l3546_2874e08891_17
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
                        value_32 = value_28.cells[value_31]
                        value_32 = value_32._value if not value_32._state else value_32.get()
                        value_33 = local_t2p_l3543_ede67e72dd_6
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_35 = local_t2p_l3544_2be246cb3f_7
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
                        value_38 = value_34.cells[value_37]
                        value_38 = value_38._value if not value_38._state else value_38.get()
                        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_32, value_38, True)
                        if value_39:
                            local_t2p_l3545_d4b5320335_16 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_40 = local_t2p_l3546_2874e08891_17
                        value_41 = value_40 + 1.0
                        local_t2p_l3546_2874e08891_17 = value_41
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_42 = local_t2p_l3545_d4b5320335_16
                value_43 = not (value_42)
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l3540_d838e5a9ca_1
                    value_46 = local_t2p_l3543_ede67e72dd_6
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l3544_2be246cb3f_7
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
                    value_51 = value_47.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_45, value_51, True, True)
                    value_44 = value_52
                if value_44:
                    value_53 = local_t2p_l3540_d838e5a9ca_1
                    value_54 = local_t2p_l3543_ede67e72dd_6
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = local_t2p_l3544_2be246cb3f_7
                    value_57 = value_56
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_55.cells):
                        raise PortableFault(1, None)
                    value_59 = value_55.cells[value_58]
                    value_59 = value_59._value if not value_59._state else value_59.get()
                    value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_59, True)
                    local_t2p_l3547_e330ba1c89_60 = value_60
                    value_62 = local_t2p_l3542_fcfa1af462_3
                    if value_62:
                        value_63 = local_t2p_l3539_4b049d8197_0
                        value_64 = local_t2p_l3543_ede67e72dd_6
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64._value if not value_64._state else value_64.get()
                        value_66 = local_t2p_l3544_2be246cb3f_7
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
                        value_69 = value_65.cells[value_68]
                        value_69 = value_69._value if not value_69._state else value_69.get()
                        value_70 = local_t2p_l3547_e330ba1c89_60
                        value_71 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_63, value_69, value_70, True)
                    else:
                        value_72 = local_t2p_l3539_4b049d8197_0
                        value_73 = local_t2p_l3543_ede67e72dd_6
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = local_t2p_l3544_2be246cb3f_7
                        value_76 = value_75
                        if math.isnan(value_76):
                            value_76 = 0
                        elif math.isinf(value_76):
                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                        else:
                            value_76 = int(value_76)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        if value_77 < 0 or value_77 >= len(value_74.cells):
                            raise PortableFault(1, None)
                        value_78 = value_74.cells[value_77]
                        value_78 = value_78._value if not value_78._state else value_78.get()
                        value_79 = local_t2p_l3547_e330ba1c89_60
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_72, value_78, value_79, True, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_81 = local_t2p_l3544_2be246cb3f_7
                value_82 = value_81 + 1.0
                local_t2p_l3544_2be246cb3f_7 = value_82
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4 = False
def fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4(state, local_t2p_l3552_4dad09ffde_0, local_t2p_l3553_e54d6aaa1b_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4"
    if not _by_value:
        local_t2p_l3552_4dad09ffde_0 = local_t2p_l3552_4dad09ffde_0._value if not local_t2p_l3552_4dad09ffde_0._state else local_t2p_l3552_4dad09ffde_0.get()
        local_t2p_l3553_e54d6aaa1b_1 = local_t2p_l3553_e54d6aaa1b_1._value if not local_t2p_l3553_e54d6aaa1b_1._state else local_t2p_l3553_e54d6aaa1b_1.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4060_f353c165b4 = True
    try:
        value_3 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c
        value_3 = value_3._value if not value_3._state else value_3.get()
        if value_3:
            value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a source host session is already installed", True)
        else:
            pass
        value_5 = local_t2p_l3552_4dad09ffde_0
        state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c.value = value_5
        value_6 = local_t2p_l3553_e54d6aaa1b_1
        state.global_t2p_rt_core_ts_realmHostRelease_404893___1f7f74d884.value = value_6
        state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c.value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7 = False
def fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7"
    global _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c
        value_1 = value_1._value if not value_1._state else value_1.get()
        if value_1:
            value_2 = state.global_t2p_rt_core_ts_realmHostRelease_404893___1f7f74d884
            value_2 = value_2._value if not value_2._state else value_2.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.invoke()
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408565____540c78693f = False
def fn_t2p_rt_core_ts_t2p_top_408565____540c78693f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408565____540c78693f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408565____540c78693f, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408565____540c78693f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408565____540c78693f = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Function.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04 = False
def fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04(state, local_t2p_l3568_9929d6fc6f_0, local_t2p_l3569_ec4e60a7e1_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04"
    if not _by_value:
        local_t2p_l3568_9929d6fc6f_0 = local_t2p_l3568_9929d6fc6f_0._value if not local_t2p_l3568_9929d6fc6f_0._state else local_t2p_l3568_9929d6fc6f_0.get()
        local_t2p_l3569_ec4e60a7e1_1 = local_t2p_l3569_ec4e60a7e1_1._value if not local_t2p_l3569_ec4e60a7e1_1._state else local_t2p_l3569_ec4e60a7e1_1.get()
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04 = True
    try:
        value_3 = local_t2p_l3569_ec4e60a7e1_1
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, value_3, True)
        local_t2p_l3570_2af2e6821a_4 = value_4
        value_6 = None
        try:
            try:
                value_8 = local_t2p_l3568_9929d6fc6f_0
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.invoke()
            except _Thrown as value_7:
                raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    value_10 = local_t2p_l3570_2af2e6821a_4
                    state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_10
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318 = False
def fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318(state, local_t2p_l3596_87c73fa29a_0, local_t2p_l3597_e50f116729_1, local_t2p_l3598_14812506e4_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318"
    if not _by_value:
        local_t2p_l3596_87c73fa29a_0 = local_t2p_l3596_87c73fa29a_0._value if not local_t2p_l3596_87c73fa29a_0._state else local_t2p_l3596_87c73fa29a_0.get()
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318 = True
    try:
        value_4 = local_t2p_l3596_87c73fa29a_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l3599_59742fc62b_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l3596_87c73fa29a_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_8 is not None:
            raise value_8
        value_9._cell(0).value = value_13
        value_14 = local_t2p_l3599_59742fc62b_6
        value_15 = value_14.tag
        value_16 = value_15 == 7
        if value_16:
            value_17 = local_t2p_l3599_59742fc62b_6
            if value_17.tag != 7:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_21 = _storage._copy_f170232bf178d6(value_20, False)
            local_t2p_l3600_79c229dcbd_21 = value_21
            value_23 = local_t2p_l3600_79c229dcbd_21
            value_24 = _storage._read_tag_f170232bf178d6(value_23, None)
            value_25 = value_24 == 1
            if value_25:
                value_26 = None
                try:
                    value_28 = local_t2p_l3600_79c229dcbd_21
                    if value_28.tag != 1:
                        raise PortableFault(1, None)
                    value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_27 = value_30
                except PortableFault as value_31:
                    value_26 = value_31
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(2).value = False
                value_32 = None
                try:
                    value_34 = local_t2p_l3600_79c229dcbd_21
                    if value_34.tag != 1:
                        raise PortableFault(1, None)
                    value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_33 = value_36
                except PortableFault as value_37:
                    value_32 = value_37
                    value_33 = None
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_32 is not None:
                    raise value_32
                value_33._cell(0).value = value_38
                value_39 = None
                try:
                    value_41 = local_t2p_l3600_79c229dcbd_21
                    if value_41.tag != 1:
                        raise PortableFault(1, None)
                    value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_40 = value_43
                except PortableFault as value_44:
                    value_39 = value_44
                    value_40 = None
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_39 is not None:
                    raise value_39
                value_40._cell(1).value = value_45
            else:
                pass
        else:
            pass
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64 = False
def fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64(state):
    "Generated function: fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64"
    global _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1467_2d6539da64 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1 = False
def fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1"
    global _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_4814fa5bf1 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = False
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
        value_6 = _Cell(value_5)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_6])
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7 = False
def fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7(state):
    "Generated function: fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7"
    global _linked_fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayPrototype_64372___in_92ac1f3bd7 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = _Vector([], 0)
        local_t2p_l6_67104717c4_4 = _Cell(value_4)
        value_6 = local_t2p_l6_67104717c4_4
        value_7 = value_6
        value_8 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_9 = _Cell(value_9)
        value_11 = local_t2p_l7_cf2c831fd4_9
        value_12 = value_11
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(0.0, True, False, False, True)
        local_t2p_l8_73d7c64049_14 = _Cell(value_14)
        value_16 = local_t2p_l8_73d7c64049_14
        value_17 = value_16
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (value_8, value_13, value_18,))
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235 = False
def fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235(state):
    "Generated function: fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235"
    global _linked_fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0 = False
def fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_272077____7b73390503(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b = False
def fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_272417____d27955e067(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218 = False
def fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274558_done___ini_7a73489218 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_274558____c8f9a84337(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad = False
def fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_274967_done___ini_b3f497d2ad = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a = False
def fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_275167_done___ini_38e5faba6a = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_275167____c00513037d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_realmJobs_404568___initia_543dbc3186(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobs_404568___initia_543dbc3186"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l24_80c640f929_1 = _Cell(value_1)
        value_3 = local_t2p_l24_80c640f929_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
