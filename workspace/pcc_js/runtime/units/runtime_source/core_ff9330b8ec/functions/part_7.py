# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = False
def fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    global _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = True
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c = False
def fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
    global _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c = True
    try:
        value_3 = local_t2p_l112_d2555c70f0_0
        value_4 = local_t2p_l113_2af19f2002_1
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, value_3, value_4, True)
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l112_d2555c70f0_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_6.capacity
        try:
            value_6.cells.append(_Cell(value_13))
            value_15 = len(value_6.cells)
            value_6.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
            if value_6.capacity != value_14:
                value_6.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_16 = local_t2p_l112_d2555c70f0_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l113_2af19f2002_1
        value_21 = value_19.capacity
        try:
            value_19.cells.append(_Cell(value_20))
            value_22 = len(value_19.cells)
            value_19.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
            if value_19.capacity != value_21:
                value_19.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a = False
def fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
        local_t2p_l146_e0c98ecf34_1 = local_t2p_l146_e0c98ecf34_1._value if not local_t2p_l146_e0c98ecf34_1._state else local_t2p_l146_e0c98ecf34_1.get()
    global _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a = True
    try:
        local_t2p_l147_f90dc91665_2 = 0.0
        while True:
            value_4 = local_t2p_l147_f90dc91665_2
            value_5 = local_t2p_l145_0cd52f4c23_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l145_0cd52f4c23_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l147_f90dc91665_2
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
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = local_t2p_l146_e0c98ecf34_1
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
                if value_19:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l147_f90dc91665_2
                value_21 = value_20 + 1.0
                local_t2p_l147_f90dc91665_2 = value_21
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14 = False
def fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14"
    if not _by_value:
        local_t2p_l216_8c17a7d239_0 = local_t2p_l216_8c17a7d239_0._value if not local_t2p_l216_8c17a7d239_0._state else local_t2p_l216_8c17a7d239_0.get()
        local_t2p_l217_b4ca42f6f8_1 = local_t2p_l217_b4ca42f6f8_1._value if not local_t2p_l217_b4ca42f6f8_1._state else local_t2p_l217_b4ca42f6f8_1.get()
    global _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14 = True
    try:
        value_3 = local_t2p_l216_8c17a7d239_0
        value_4 = local_t2p_l217_b4ca42f6f8_1
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_3, value_4, True)
        local_t2p_l218_d0778f7314_5 = value_5
        value_7 = local_t2p_l216_8c17a7d239_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = _storage._copy_f170232bf178d6(value_9, False)
        local_t2p_l219_02df5149c4_10 = value_10
        value_12 = local_t2p_l218_d0778f7314_5
        value_13 = value_12 >= 0.0
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l219_02df5149c4_10
            value_16 = _storage._read_tag_f170232bf178d6(value_15, None)
            value_17 = value_16 == 31
            value_14 = value_17
        if value_14:
            value_18 = None
            try:
                value_20 = local_t2p_l219_02df5149c4_10
                if value_20.tag != 31:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l218_d0778f7314_5
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_19 = value_27
            except PortableFault as value_28:
                value_18 = value_28
                value_19 = None
            if value_18 is not None:
                raise value_18
            value_19._cell(3).value = False
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39 = False
def fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
        local_t2p_l227_2d4d13c241_1 = local_t2p_l227_2d4d13c241_1._value if not local_t2p_l227_2d4d13c241_1._state else local_t2p_l227_2d4d13c241_1.get()
        local_t2p_l228_6a7fb1bc94_2 = local_t2p_l228_6a7fb1bc94_2._value if not local_t2p_l228_6a7fb1bc94_2._state else local_t2p_l228_6a7fb1bc94_2.get()
        local_t2p_l229_5aaa784563_3 = local_t2p_l229_5aaa784563_3._value if not local_t2p_l229_5aaa784563_3._state else local_t2p_l229_5aaa784563_3.get()
    global _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39 = True
    try:
        value_5 = local_t2p_l226_6c9e9c148d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = local_t2p_l227_2d4d13c241_1
        value_10 = local_t2p_l228_6a7fb1bc94_2
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l229_5aaa784563_3
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_9, value_10, value_11, value_12, False, value_13, True, True, "")
        local_t2p_l230_8e22a7c75d_14 = _Cell(value_14)
        value_16 = local_t2p_l230_8e22a7c75d_14
        value_17 = value_16
        value_18 = value_8.capacity
        try:
            value_8.cells.append(_Cell(value_17))
            value_19 = len(value_8.cells)
            value_8.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
            if value_8.capacity != value_18:
                value_8.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657 = False
def fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657"
    if not _by_value:
        local_t2p_l270_e75ef8568a_0 = local_t2p_l270_e75ef8568a_0._value if not local_t2p_l270_e75ef8568a_0._state else local_t2p_l270_e75ef8568a_0.get()
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
        local_t2p_l272_de3e04135b_2 = local_t2p_l272_de3e04135b_2._value if not local_t2p_l272_de3e04135b_2._state else local_t2p_l272_de3e04135b_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657 = True
    try:
        value_4 = local_t2p_l270_e75ef8568a_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l270_e75ef8568a_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        value_9 = local_t2p_l271_bf8de92c10_1
        value_10 = local_t2p_l272_de3e04135b_2
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_8, value_9, value_10, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, local_t2p_l347_8684e3be51_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isIntegral_51758____9264900b58"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
    _leaf_result = None
    value_2 = local_t2p_l347_8684e3be51_0
    if 1.0 == 0.0:
        value_3 = float('nan')
    else:
        try:
            value_3 = math.fmod(value_2, 1.0)
        except ValueError:
            value_3 = float('nan')
    value_4 = value_3 == 0.0
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, local_t2p_l354_3cc7795cc5_0, local_t2p_l355_f589554cb5_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_viewNumber_52439____6771415307"
    if not _by_value:
        local_t2p_l354_3cc7795cc5_0 = local_t2p_l354_3cc7795cc5_0._value if not local_t2p_l354_3cc7795cc5_0._state else local_t2p_l354_3cc7795cc5_0.get()
        local_t2p_l355_f589554cb5_1 = local_t2p_l355_f589554cb5_1._value if not local_t2p_l355_f589554cb5_1._state else local_t2p_l355_f589554cb5_1.get()
    try:
        value_3 = local_t2p_l355_f589554cb5_1
        value_4 = value_3 >= 0.0
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l355_f589554cb5_1
            value_7 = local_t2p_l354_3cc7795cc5_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_10 = value_6 < value_9
            value_5 = value_10
        value_11 = value_5
        if value_5:
            value_12 = local_t2p_l355_f589554cb5_1
            if 1.0 == 0.0:
                value_13 = float('nan')
            else:
                try:
                    value_13 = math.fmod(value_12, 1.0)
                except ValueError:
                    value_13 = float('nan')
            value_14 = value_13 == 0.0
            value_11 = value_14
        if value_11:
            value_16 = local_t2p_l355_f589554cb5_1
            value_15 = value_16
        else:
            value_17 = -(1.0)
            value_15 = value_17
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40 = False
def fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1, local_t2p_l360_0fb3d2e78f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40"
    if not _by_value:
        local_t2p_l358_0a0b7adb78_0 = local_t2p_l358_0a0b7adb78_0._value if not local_t2p_l358_0a0b7adb78_0._state else local_t2p_l358_0a0b7adb78_0.get()
        local_t2p_l359_4d42653e51_1 = local_t2p_l359_4d42653e51_1._value if not local_t2p_l359_4d42653e51_1._state else local_t2p_l359_4d42653e51_1.get()
        local_t2p_l360_0fb3d2e78f_2 = local_t2p_l360_0fb3d2e78f_2._value if not local_t2p_l360_0fb3d2e78f_2._state else local_t2p_l360_0fb3d2e78f_2.get()
    global _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40 = True
    try:
        value_4 = local_t2p_l358_0a0b7adb78_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = value_6 > 0.0
        if value_7:
            value_8 = local_t2p_l358_0a0b7adb78_0
            value_9 = local_t2p_l359_4d42653e51_1
            value_10 = local_t2p_l360_0fb3d2e78f_2
            value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28(state, value_8, value_9, value_10, True)
            return None
        else:
            pass
        value_12 = local_t2p_l360_0fb3d2e78f_2
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d(state, value_12, True)
        local_t2p_l361_5f6d7b4964_13 = value_13
        value_15 = local_t2p_l359_4d42653e51_1
        value_16 = value_15 >= 0.0
        if value_16:
            value_17 = None
            try:
                value_19 = local_t2p_l358_0a0b7adb78_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_18 = value_24
            except PortableFault as value_25:
                value_17 = value_25
                value_18 = None
            value_26 = local_t2p_l358_0a0b7adb78_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
            value_29 = local_t2p_l359_4d42653e51_1
            value_30 = value_28 + value_29
            value_31 = value_30
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = local_t2p_l361_5f6d7b4964_13
            if value_17 is not None:
                raise value_17
            if value_32 < 0 or value_32 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_18.cells[value_32].value = value_33
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, local_t2p_l371_6ecd3c440e_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d"
    if not _by_value:
        local_t2p_l371_6ecd3c440e_0 = local_t2p_l371_6ecd3c440e_0._value if not local_t2p_l371_6ecd3c440e_0._state else local_t2p_l371_6ecd3c440e_0.get()
    try:
        local_t2p_l372_e9c71ca793_1 = 1.0
        local_t2p_l373_fd1ef3ff75_2 = 0.0
        while True:
            value_4 = local_t2p_l373_fd1ef3ff75_2
            value_5 = local_t2p_l371_6ecd3c440e_0
            value_6 = value_4 < value_5
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l372_e9c71ca793_1
                value_9 = value_8 * 2.0
                local_t2p_l372_e9c71ca793_1 = value_9
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_10 = local_t2p_l373_fd1ef3ff75_2
                value_11 = value_10 + 1.0
                local_t2p_l373_fd1ef3ff75_2 = value_11
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l374_9ec5c4477e_11 = 0.0
        while True:
            value_13 = local_t2p_l374_9ec5c4477e_11
            value_14 = local_t2p_l371_6ecd3c440e_0
            value_15 = value_13 > value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l372_e9c71ca793_1
                if 2.0 == 0.0:
                    value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                else:
                    value_18 = value_17 / 2.0
                local_t2p_l372_e9c71ca793_1 = value_18
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_19 = local_t2p_l374_9ec5c4477e_11
                value_20 = value_19 - 1.0
                local_t2p_l374_9ec5c4477e_11 = value_20
            except _Continue:
                continue
            except _Break:
                break
        value_21 = local_t2p_l372_e9c71ca793_1
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, local_t2p_l473_c953517ffb_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_numberKey_64285____d577227c50"
    if not _by_value:
        local_t2p_l473_c953517ffb_0 = local_t2p_l473_c953517ffb_0._value if not local_t2p_l473_c953517ffb_0._state else local_t2p_l473_c953517ffb_0.get()
    try:
        value_2 = local_t2p_l473_c953517ffb_0
        local_t2p_l474_1c07885d0b_2 = value_2
        value_4 = local_t2p_l474_1c07885d0b_2
        value_5 = value_4 == 0.0
        if value_5:
            value_6 = "0"
        else:
            value_7 = local_t2p_l474_1c07885d0b_2
            value_8 = _t2p_float_text(value_7, 64, "Decimal")
            value_6 = value_8
        value_9 = value_6
        value_10 = value_9 + ""
        value_11 = "" + value_10
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705 = False
def fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l530_ba9203539e_4, local_t2p_l531_fc838e851f_5, local_t2p_l532_691e756ac2_6, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
        local_t2p_l528_c499f3437c_2 = local_t2p_l528_c499f3437c_2._value if not local_t2p_l528_c499f3437c_2._state else local_t2p_l528_c499f3437c_2.get()
        local_t2p_l529_e1ecbfe862_3 = local_t2p_l529_e1ecbfe862_3._value if not local_t2p_l529_e1ecbfe862_3._state else local_t2p_l529_e1ecbfe862_3.get()
        local_t2p_l530_ba9203539e_4 = local_t2p_l530_ba9203539e_4._value if not local_t2p_l530_ba9203539e_4._state else local_t2p_l530_ba9203539e_4.get()
        local_t2p_l531_fc838e851f_5 = local_t2p_l531_fc838e851f_5._value if not local_t2p_l531_fc838e851f_5._state else local_t2p_l531_fc838e851f_5.get()
        local_t2p_l532_691e756ac2_6 = local_t2p_l532_691e756ac2_6._value if not local_t2p_l532_691e756ac2_6._state else local_t2p_l532_691e756ac2_6.get()
    global _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705 = True
    try:
        value_8 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l526_573d1a5220_0
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_8, value_9, True)
        local_t2p_l533_ecda6dd5e5_10 = value_10
        value_12 = local_t2p_l533_ecda6dd5e5_10
        value_13 = value_12 >= 0.0
        if value_13:
            value_14 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
            value_14 = value_14._value if not value_14._state else value_14.get()
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = local_t2p_l533_ecda6dd5e5_10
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
            value_19 = value_15.cells[value_18]
            value_19 = value_19._value if not value_19._state else value_19.get()
            return value_19
        else:
            pass
        value_20 = local_t2p_l527_e0c5459c24_1
        value_21 = local_t2p_l528_c499f3437c_2
        value_22 = local_t2p_l529_e1ecbfe862_3
        value_23 = local_t2p_l530_ba9203539e_4
        value_24 = local_t2p_l531_fc838e851f_5
        value_25 = local_t2p_l532_691e756ac2_6
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_20, value_21, value_22, value_23, value_24, value_25, True)
        local_t2p_l534_4bfc2a95c8_26 = value_26
        value_28 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = local_t2p_l526_573d1a5220_0
        value_30 = fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_28, value_29, True)
        value_31 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0
        value_31 = value_31._value if not value_31._state else value_31.get()
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = local_t2p_l534_4bfc2a95c8_26
        value_34 = value_32.capacity
        try:
            value_32.cells.append(_Cell(value_33))
            value_35 = len(value_32.cells)
            value_32.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
            if value_32.capacity != value_34:
                value_32.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_36 = local_t2p_l534_4bfc2a95c8_26
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8 = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, local_t2p_l626_61cc1c48af_0, local_t2p_l627_ec02110cf1_1, local_t2p_l628_7e537a3793_2, local_t2p_l629_84820646ce_3, local_t2p_l630_3cf3c6f06c_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8"
    if not _by_value:
        local_t2p_l626_61cc1c48af_0 = local_t2p_l626_61cc1c48af_0._value if not local_t2p_l626_61cc1c48af_0._state else local_t2p_l626_61cc1c48af_0.get()
        local_t2p_l627_ec02110cf1_1 = local_t2p_l627_ec02110cf1_1._value if not local_t2p_l627_ec02110cf1_1._state else local_t2p_l627_ec02110cf1_1.get()
        local_t2p_l628_7e537a3793_2 = local_t2p_l628_7e537a3793_2._value if not local_t2p_l628_7e537a3793_2._state else local_t2p_l628_7e537a3793_2.get()
        local_t2p_l629_84820646ce_3 = local_t2p_l629_84820646ce_3._value if not local_t2p_l629_84820646ce_3._state else local_t2p_l629_84820646ce_3.get()
        local_t2p_l630_3cf3c6f06c_4 = local_t2p_l630_3cf3c6f06c_4._value if not local_t2p_l630_3cf3c6f06c_4._state else local_t2p_l630_3cf3c6f06c_4.get()
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8 = True
    try:
        value_6 = local_t2p_l626_61cc1c48af_0
        value_7 = local_t2p_l627_ec02110cf1_1
        value_8 = local_t2p_l628_7e537a3793_2
        value_9 = local_t2p_l629_84820646ce_3
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = value_12.clone() if value_12 is not None else None
                value_14 = _Cell(value_13)
                return value_11(value_14)
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3), (state, capture0,))
        value_15 = value_11(value_10)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_6, value_7, value_8, False, True, value_15, True)
        local_t2p_l631_a651988f89_16 = value_16
        value_18 = local_t2p_l631_a651988f89_16
        value_19 = value_18.tag
        value_20 = value_19 != 7
        if value_20:
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_21
        else:
            pass
        value_22 = None
        try:
            value_24 = local_t2p_l631_a651988f89_16
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_23 = value_26
        except PortableFault as value_27:
            value_22 = value_27
            value_23 = None
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, False, True)
        if value_22 is not None:
            raise value_22
        value_23._cell(0).value = value_28
        value_29 = local_t2p_l631_a651988f89_16
        if value_29.tag != 7:
            raise PortableFault(1, None)
        value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
        value_31 = local_t2p_l630_3cf3c6f06c_4
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, "prototype", value_31, False, True, False, True)
        value_33 = local_t2p_l631_a651988f89_16
        if value_33.tag != 7:
            raise PortableFault(1, None)
        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_34, "GeneratorFunction.instance", True)
        value_36 = local_t2p_l631_a651988f89_16
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5 = False
def fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5"
    if not _by_value:
        local_t2p_l719_923b901014_0 = local_t2p_l719_923b901014_0._value if not local_t2p_l719_923b901014_0._state else local_t2p_l719_923b901014_0.get()
        local_t2p_l720_5eb1284116_1 = local_t2p_l720_5eb1284116_1._value if not local_t2p_l720_5eb1284116_1._state else local_t2p_l720_5eb1284116_1.get()
    global _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5 = True
    try:
        value_3 = local_t2p_l719_923b901014_0
        value_4 = local_t2p_l720_5eb1284116_1
        value_5 = local_t2p_l719_923b901014_0
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_3, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da = False
def fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da(state, local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, local_t2p_l747_6887dac200_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da"
    if not _by_value:
        local_t2p_l745_f8b0d923a9_0 = local_t2p_l745_f8b0d923a9_0._value if not local_t2p_l745_f8b0d923a9_0._state else local_t2p_l745_f8b0d923a9_0.get()
        local_t2p_l746_59fb67cb5d_1 = local_t2p_l746_59fb67cb5d_1._value if not local_t2p_l746_59fb67cb5d_1._state else local_t2p_l746_59fb67cb5d_1.get()
        local_t2p_l747_6887dac200_2 = local_t2p_l747_6887dac200_2._value if not local_t2p_l747_6887dac200_2._state else local_t2p_l747_6887dac200_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da = True
    try:
        value_4 = local_t2p_l745_f8b0d923a9_0
        value_5 = local_t2p_l746_59fb67cb5d_1
        value_6 = local_t2p_l747_6887dac200_2
        value_7 = local_t2p_l745_f8b0d923a9_0
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_4, value_5, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef = False
def fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef(state, local_t2p_l825_ee2860b1a6_0, local_t2p_l826_eb84f48600_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef"
    if not _by_value:
        local_t2p_l825_ee2860b1a6_0 = local_t2p_l825_ee2860b1a6_0._value if not local_t2p_l825_ee2860b1a6_0._state else local_t2p_l825_ee2860b1a6_0.get()
        local_t2p_l826_eb84f48600_1 = local_t2p_l826_eb84f48600_1._value if not local_t2p_l826_eb84f48600_1._state else local_t2p_l826_eb84f48600_1.get()
    global _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef = True
    try:
        value_3 = local_t2p_l825_ee2860b1a6_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l825_ee2860b1a6_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_6 = value_10
        if value_6:
            value_11 = local_t2p_l826_eb84f48600_1
            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = _Vector([], 0)
            local_t2p_l827_cb9fe9de61_14 = _Cell(value_14)
            value_16 = local_t2p_l827_cb9fe9de61_14
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(False, value_12, value_13, value_17)
            local_t2p_l828_23cbb029ff_18 = _Cell(value_18)
            value_20 = local_t2p_l828_23cbb029ff_18
            value_21 = value_20
            local_t2p_l829_99e41982d7_21 = value_21
            value_23 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47
            value_23 = value_23._value if not value_23._state else value_23.get()
            value_24 = local_t2p_l825_ee2860b1a6_0
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            value_26 = local_t2p_l829_99e41982d7_21
            if not isinstance(value_23, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_23.check(state._heap, value_25, 1, "t2p: invalid weak-table handle")
            value_23.set_entry(value_25, value_26)
        else:
            pass
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8 = False
def fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, local_t2p_l872_b37558516d_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8"
    if not _by_value:
        local_t2p_l872_b37558516d_0 = local_t2p_l872_b37558516d_0._value if not local_t2p_l872_b37558516d_0._state else local_t2p_l872_b37558516d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state)
        value_3 = local_t2p_l872_b37558516d_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a = False
def fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, local_t2p_l985_b7ab385b8e_0, local_t2p_l986_7abf4359b2_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a"
    if not _by_value:
        local_t2p_l985_b7ab385b8e_0 = local_t2p_l985_b7ab385b8e_0._value if not local_t2p_l985_b7ab385b8e_0._state else local_t2p_l985_b7ab385b8e_0.get()
        local_t2p_l986_7abf4359b2_1 = local_t2p_l986_7abf4359b2_1._value if not local_t2p_l986_7abf4359b2_1._state else local_t2p_l986_7abf4359b2_1.get()
    global _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a = True
    try:
        value_3 = local_t2p_l985_b7ab385b8e_0
        local_t2p_l987_128bf4d0e4_3 = _Cell(value_3)
        while True:
            value_5 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
            value_6 = value_5.tag
            value_7 = value_6 == 7
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
                value_14 = value_13 == 1
                if value_14:
                    value_15 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                    value_16 = local_t2p_l986_7abf4359b2_1
                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5(state, value_15, value_16, True)
                    return value_17
                else:
                    pass
                value_18 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                value_19 = local_t2p_l986_7abf4359b2_1
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_18, value_19, True)
                if value_20:
                    return True
                else:
                    pass
                value_21 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                value_25 = _storage._read_tag_f170232bf178d6(value_24, None)
                value_26 = value_25 == 33
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                    if value_28.tag != 7:
                        raise PortableFault(1, None)
                    value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                    if value_31.tag != 33:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    value_33 = local_t2p_l986_7abf4359b2_1
                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_32, value_33, True)
                    value_35 = -(1.0)
                    value_36 = value_34 == value_35
                    value_27 = value_36
                if value_27:
                    return False
                else:
                    pass
                value_37 = local_t2p_l987_128bf4d0e4_3._value if not local_t2p_l987_128bf4d0e4_3._state else local_t2p_l987_128bf4d0e4_3.get()
                if value_37.tag != 7:
                    raise PortableFault(1, None)
                value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_38, True)
                local_t2p_l987_128bf4d0e4_3._value = value_39
                local_t2p_l987_128bf4d0e4_3._state = 0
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

_linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744 = False
def fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744(state, local_t2p_l1008_bf0a245b94_0, local_t2p_l1009_59750beb02_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744"
    if not _by_value:
        local_t2p_l1009_59750beb02_1 = local_t2p_l1009_59750beb02_1._value if not local_t2p_l1009_59750beb02_1._state else local_t2p_l1009_59750beb02_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744 = True
    try:
        value_3 = local_t2p_l1009_59750beb02_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l1010_9d06159309_4 = value_4
        value_6 = local_t2p_l1010_9d06159309_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.ownKeys called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l1010_9d06159309_4
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_10, True)
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d = False
def fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d(state, local_t2p_l1134_0760a10d62_0, local_t2p_l1135_2adecf0759_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d"
    if not _by_value:
        local_t2p_l1134_0760a10d62_0 = local_t2p_l1134_0760a10d62_0._value if not local_t2p_l1134_0760a10d62_0._state else local_t2p_l1134_0760a10d62_0.get()
    global _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d = True
    try:
        value_3 = local_t2p_l1134_0760a10d62_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, value_3, "BigInt.prototype.valueOf", True)
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_5,))
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47 = False
def fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, local_t2p_l1253_e44fae6421_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47"
    if not _by_value:
        local_t2p_l1253_e44fae6421_0 = local_t2p_l1253_e44fae6421_0._value if not local_t2p_l1253_e44fae6421_0._state else local_t2p_l1253_e44fae6421_0.get()
    global _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47, unit_4d89f1d7a209, unit_51fda80c043a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47 = True
    try:
        value_2 = local_t2p_l1253_e44fae6421_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_6 = local_t2p_l1253_e44fae6421_0
            value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_6, "string", True)
            value_5 = value_7
        else:
            value_8 = local_t2p_l1253_e44fae6421_0
            value_5 = value_8
        local_t2p_l1254_322aa9bc6c_8 = value_5
        value_10 = local_t2p_l1254_322aa9bc6c_8
        value_11 = value_10.tag
        value_12 = value_11 == 5
        if value_12:
            value_13 = local_t2p_l1254_322aa9bc6c_8
            if value_13.tag != 5:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_14, True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l1254_322aa9bc6c_8
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_16, True)
        value_18 = value_17.encode('utf-16-le')
        def value_19(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_20 = value_19(value_18)
        local_t2p_l1255_7c2e749da2_20 = _Cell(value_20)
        value_22 = local_t2p_l1255_7c2e749da2_20
        value_23 = value_22
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4 = False
def fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4(state, local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4"
    if not _by_value:
        local_t2p_l1325_1b71715160_0 = local_t2p_l1325_1b71715160_0._value if not local_t2p_l1325_1b71715160_0._state else local_t2p_l1325_1b71715160_0.get()
        local_t2p_l1326_d8536add1b_1 = local_t2p_l1326_d8536add1b_1._value if not local_t2p_l1326_d8536add1b_1._state else local_t2p_l1326_d8536add1b_1.get()
    global _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4 = True
    try:
        value_3 = local_t2p_l1325_1b71715160_0
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_3, "at", True)
        local_t2p_l1327_535037eea0_4 = value_4
        value_6 = local_t2p_l1326_d8536add1b_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l1328_df27689e03_8 = value_8
        value_10 = local_t2p_l1328_df27689e03_8
        value_11 = value_10 >= 0.0
        if value_11:
            value_13 = local_t2p_l1328_df27689e03_8
            value_12 = value_13
        else:
            value_14 = local_t2p_l1327_535037eea0_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = local_t2p_l1328_df27689e03_8
            value_20 = value_18 + value_19
            value_12 = value_20
        local_t2p_l1329_27b9b079a7_20 = value_12
        value_22 = local_t2p_l1329_27b9b079a7_20
        value_23 = value_22 < 0.0
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l1329_27b9b079a7_20
            value_26 = local_t2p_l1327_535037eea0_4
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_25 >= value_30
            value_24 = value_31
        if value_24:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l1327_535037eea0_4
        value_34 = local_t2p_l1329_27b9b079a7_20
        value_35 = local_t2p_l1329_27b9b079a7_20
        value_36 = value_35 + 1.0
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_33, value_34, value_36, True)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425 = False
def fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425(state, local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425"
    if not _by_value:
        local_t2p_l1330_c9453930cf_0 = local_t2p_l1330_c9453930cf_0._value if not local_t2p_l1330_c9453930cf_0._state else local_t2p_l1330_c9453930cf_0.get()
        local_t2p_l1331_4485f46601_1 = local_t2p_l1331_4485f46601_1._value if not local_t2p_l1331_4485f46601_1._state else local_t2p_l1331_4485f46601_1.get()
    global _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425 = True
    try:
        value_3 = local_t2p_l1330_c9453930cf_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "indexOf", True)
        local_t2p_l1332_d3a753b02b_4 = value_4
        value_6 = local_t2p_l1331_4485f46601_1
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_6, 0.0, True)
        local_t2p_l1333_9295fcca58_7 = value_7
        value_9 = local_t2p_l1331_4485f46601_1
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_10, True)
        value_12 = local_t2p_l1332_d3a753b02b_4
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_11, 0.0, value_16, True)
        local_t2p_l1334_c303ee934b_17 = value_17
        value_19 = local_t2p_l1332_d3a753b02b_4
        value_20 = local_t2p_l1333_9295fcca58_7
        value_21 = local_t2p_l1334_c303ee934b_17
        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_19, value_20, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959 = False
def fn_t2p_rt_core_ts_stringMatch_178797____c10615c959(state, local_t2p_l1502_4282b984c5_0, local_t2p_l1503_c15165fe78_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringMatch_178797____c10615c959"
    if not _by_value:
        local_t2p_l1502_4282b984c5_0 = local_t2p_l1502_4282b984c5_0._value if not local_t2p_l1502_4282b984c5_0._state else local_t2p_l1502_4282b984c5_0.get()
        local_t2p_l1503_c15165fe78_1 = local_t2p_l1503_c15165fe78_1._value if not local_t2p_l1503_c15165fe78_1._state else local_t2p_l1503_c15165fe78_1.get()
    global _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959 = True
    try:
        value_3 = local_t2p_l1502_4282b984c5_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1503_c15165fe78_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l1504_5bcf5dec1c_6 = value_6
        value_8 = local_t2p_l1504_5bcf5dec1c_6
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_8, "match", True)
        local_t2p_l1505_d5ef840ef8_9 = value_9
        value_11 = local_t2p_l1505_d5ef840ef8_9
        value_12 = value_11.tag
        value_13 = value_12 != 0
        if value_13:
            value_14 = local_t2p_l1505_d5ef840ef8_9
            value_15 = local_t2p_l1504_5bcf5dec1c_6
            value_16 = local_t2p_l1502_4282b984c5_0
            value_17 = _Cell(value_16)
            value_18 = _Vector([value_17], 1)
            local_t2p_l1506_64be332e84_18 = _Cell(value_18)
            value_20 = local_t2p_l1506_64be332e84_18
            value_21 = value_20
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_14, value_15, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l1502_4282b984c5_0
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        local_t2p_l1507_9728d5a870_26 = value_26
        value_28 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
        value_28 = value_28._value if not value_28._state else value_28.get()
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = local_t2p_l1504_5bcf5dec1c_6
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l1508_b6b480bde9_34 = _Cell(value_34)
        value_36 = local_t2p_l1508_b6b480bde9_34
        value_37 = value_36
        if value_30 is None:
            raise PortableFault(1, None)
        value_38 = value_30.invoke(value_31, value_37)
        local_t2p_l1509_b53483743d_38 = value_38
        value_40 = local_t2p_l1509_b53483743d_38
        value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "match", True)
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        value_43 = local_t2p_l1509_b53483743d_38
        value_44 = local_t2p_l1507_9728d5a870_26
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l1510_6138a3bfe8_46 = _Cell(value_46)
        value_48 = local_t2p_l1510_6138a3bfe8_46
        value_49 = value_48
        value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_42, value_43, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8 = False
def fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8(state, local_t2p_l1662_2eeae88397_0, local_t2p_l1663_6fcafa651f_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8"
    if not _by_value:
        local_t2p_l1662_2eeae88397_0 = local_t2p_l1662_2eeae88397_0._value if not local_t2p_l1662_2eeae88397_0._state else local_t2p_l1662_2eeae88397_0.get()
        local_t2p_l1663_6fcafa651f_1 = local_t2p_l1663_6fcafa651f_1._value if not local_t2p_l1663_6fcafa651f_1._state else local_t2p_l1663_6fcafa651f_1.get()
    global _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8 = True
    try:
        local_t2p_l1664_c9faccc141_2 = ""
        local_t2p_l1665_b144d6a97b_3 = 0.0
        while True:
            value_5 = local_t2p_l1665_b144d6a97b_3
            value_6 = local_t2p_l1662_2eeae88397_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_5 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l1665_b144d6a97b_3
                value_14 = value_13 > 0.0
                if value_14:
                    value_15 = local_t2p_l1664_c9faccc141_2
                    value_16 = local_t2p_l1663_6fcafa651f_1
                    value_17 = value_15 + value_16
                    local_t2p_l1664_c9faccc141_2 = value_17
                else:
                    pass
                value_18 = local_t2p_l1662_2eeae88397_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l1665_b144d6a97b_3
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
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                local_t2p_l1666_30135c028e_23 = value_23
                value_25 = local_t2p_l1666_30135c028e_23
                value_26 = value_25.tag
                value_27 = value_26 != 0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1666_30135c028e_23
                    value_30 = value_29.tag
                    value_31 = value_30 != 1
                    value_28 = value_31
                if value_28:
                    value_32 = local_t2p_l1664_c9faccc141_2
                    value_33 = local_t2p_l1666_30135c028e_23
                    value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33, True)
                    value_35 = value_32 + value_34
                    local_t2p_l1664_c9faccc141_2 = value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l1665_b144d6a97b_3
                value_37 = value_36 + 1.0
                local_t2p_l1665_b144d6a97b_3 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l1664_c9faccc141_2
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f = False
def fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f(state, local_t2p_l1667_c06ade3d60_0, local_t2p_l1668_37c393edcf_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f"
    if not _by_value:
        local_t2p_l1667_c06ade3d60_0 = local_t2p_l1667_c06ade3d60_0._value if not local_t2p_l1667_c06ade3d60_0._state else local_t2p_l1667_c06ade3d60_0.get()
        local_t2p_l1668_37c393edcf_1 = local_t2p_l1668_37c393edcf_1._value if not local_t2p_l1668_37c393edcf_1._state else local_t2p_l1668_37c393edcf_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f = True
    try:
        value_3 = local_t2p_l1667_c06ade3d60_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1669_9d7e7266e5_4 = value_4
        local_t2p_l1670_d1f716a6cc_5 = 0.0
        while True:
            value_7 = local_t2p_l1670_d1f716a6cc_5
            value_8 = local_t2p_l1668_37c393edcf_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1667_c06ade3d60_0
                value_16 = local_t2p_l1669_9d7e7266e5_4
                value_17 = local_t2p_l1668_37c393edcf_1
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l1670_d1f716a6cc_5
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_15, value_16, value_22, True)
                value_24 = local_t2p_l1669_9d7e7266e5_4
                value_25 = value_24 + 1.0
                local_t2p_l1669_9d7e7266e5_4 = value_25
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l1670_d1f716a6cc_5
                value_27 = value_26 + 1.0
                local_t2p_l1670_d1f716a6cc_5 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = local_t2p_l1667_c06ade3d60_0
        value_29 = local_t2p_l1669_9d7e7266e5_4
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_28, "length", value_31, True)
        value_33 = local_t2p_l1669_9d7e7266e5_4
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508 = False
def fn_t2p_rt_core_ts_arrayFind_205235____8433afb508(state, local_t2p_l1797_583abe6cce_0, local_t2p_l1798_f92d3c0738_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFind_205235____8433afb508"
    if not _by_value:
        local_t2p_l1797_583abe6cce_0 = local_t2p_l1797_583abe6cce_0._value if not local_t2p_l1797_583abe6cce_0._state else local_t2p_l1797_583abe6cce_0.get()
        local_t2p_l1798_f92d3c0738_1 = local_t2p_l1798_f92d3c0738_1._value if not local_t2p_l1798_f92d3c0738_1._state else local_t2p_l1798_f92d3c0738_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508 = True
    try:
        value_3 = local_t2p_l1797_583abe6cce_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1799_9a9d270da1_4 = value_4
        value_6 = local_t2p_l1798_f92d3c0738_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1800_9f6d11f8b0_7 = value_7
        value_9 = local_t2p_l1800_9f6d11f8b0_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1798_f92d3c0738_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1801_9eb8df6596_12 = value_12
        local_t2p_l1802_17c11b5b6a_13 = 0.0
        while True:
            value_15 = local_t2p_l1802_17c11b5b6a_13
            value_16 = local_t2p_l1799_9a9d270da1_4
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1797_583abe6cce_0
                value_20 = local_t2p_l1802_17c11b5b6a_13
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_19, value_20, True)
                local_t2p_l1803_f4c2f3757b_21 = value_21
                value_23 = local_t2p_l1800_9f6d11f8b0_7
                value_24 = local_t2p_l1801_9eb8df6596_12
                value_25 = local_t2p_l1803_f4c2f3757b_21
                value_26 = _Cell(value_25)
                value_27 = local_t2p_l1802_17c11b5b6a_13
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                value_30 = _Cell(value_29)
                value_31 = local_t2p_l1797_583abe6cce_0
                value_32 = _Cell(value_31)
                value_33 = _Vector([value_26, value_30, value_32], 3)
                local_t2p_l1804_e97a3c71a2_33 = _Cell(value_33)
                value_35 = local_t2p_l1804_e97a3c71a2_33
                value_36 = value_35
                value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_24, value_36, True)
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
                if value_38:
                    value_39 = local_t2p_l1803_f4c2f3757b_21
                    return value_39
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l1802_17c11b5b6a_13
                value_41 = value_40 + 1.0
                local_t2p_l1802_17c11b5b6a_13 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c = False
def fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c(state, local_t2p_l1881_7b0c7ba553_0, local_t2p_l1882_24408d83c1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c"
    if not _by_value:
        local_t2p_l1881_7b0c7ba553_0 = local_t2p_l1881_7b0c7ba553_0._value if not local_t2p_l1881_7b0c7ba553_0._state else local_t2p_l1881_7b0c7ba553_0.get()
        local_t2p_l1882_24408d83c1_1 = local_t2p_l1882_24408d83c1_1._value if not local_t2p_l1882_24408d83c1_1._state else local_t2p_l1882_24408d83c1_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1881_7b0c7ba553_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1883_7eedaf20ca_8 = _Cell(value_8)
        value_10 = local_t2p_l1883_7eedaf20ca_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l1884_e2935acd67_12 = value_12
        value_14 = local_t2p_l1884_e2935acd67_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "length", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l1885_76ecdb8310_16 = value_16
        value_18 = local_t2p_l1885_76ecdb8310_16
        value_19 = value_18 < 0.0
        if value_19:
            local_t2p_l1885_76ecdb8310_16 = 0.0
        else:
            pass
        value_20 = local_t2p_l1885_76ecdb8310_16
        value_21 = value_20 > 9007199254740991.0
        if value_21:
            local_t2p_l1885_76ecdb8310_16 = 9007199254740991.0
        else:
            pass
        value_22 = local_t2p_l1882_24408d83c1_1
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = value_26 > 0.0
        if value_27:
            value_28 = local_t2p_l1885_76ecdb8310_16
            value_29 = local_t2p_l1882_24408d83c1_1
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 + value_33
            value_35 = value_34 > 9007199254740991.0
            if value_35:
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid array length", True)
                return value_36
            else:
                pass
            value_37 = local_t2p_l1884_e2935acd67_12
            value_38 = local_t2p_l1885_76ecdb8310_16
            value_39 = local_t2p_l1882_24408d83c1_1
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = len(value_40.cells)
            value_42 = int(value_41) & ((1 << 64) - 1)
            value_43 = float(value_42)
            value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_37, value_38, 0.0, 0.0, value_43, True)
            local_t2p_l1886_7ac3c057ab_44 = 0.0
            while True:
                value_46 = local_t2p_l1886_7ac3c057ab_44
                value_47 = local_t2p_l1882_24408d83c1_1
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = len(value_48.cells)
                value_50 = int(value_49) & ((1 << 64) - 1)
                value_51 = float(value_50)
                value_52 = value_46 < value_51
                value_53 = value_52
                if not value_53:
                    break
                try:
                    value_54 = local_t2p_l1884_e2935acd67_12
                    value_55 = local_t2p_l1886_7ac3c057ab_44
                    value_56 = local_t2p_l1882_24408d83c1_1
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = local_t2p_l1886_7ac3c057ab_44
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
                    value_61 = value_57.cells[value_60]
                    value_61 = value_61._value if not value_61._state else value_61.get()
                    value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_54, value_55, value_61, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_63 = local_t2p_l1886_7ac3c057ab_44
                    value_64 = value_63 + 1.0
                    local_t2p_l1886_7ac3c057ab_44 = value_64
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_65 = local_t2p_l1884_e2935acd67_12
        value_66 = local_t2p_l1885_76ecdb8310_16
        value_67 = local_t2p_l1882_24408d83c1_1
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = len(value_68.cells)
        value_70 = int(value_69) & ((1 << 64) - 1)
        value_71 = float(value_70)
        value_72 = value_66 + value_71
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_65, "length", value_74, True)
        value_76 = local_t2p_l1885_76ecdb8310_16
        value_77 = local_t2p_l1882_24408d83c1_1
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = len(value_78.cells)
        value_80 = int(value_79) & ((1 << 64) - 1)
        value_81 = float(value_80)
        value_82 = value_76 + value_81
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_83,))
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231 = False
def fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231(state, local_t2p_l2218_286f39190c_0, local_t2p_l2219_71a3c29293_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231"
    if not _by_value:
        local_t2p_l2219_71a3c29293_1 = local_t2p_l2219_71a3c29293_1._value if not local_t2p_l2219_71a3c29293_1._state else local_t2p_l2219_71a3c29293_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231 = True
    try:
        value_3 = local_t2p_l2219_71a3c29293_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2220_a1cb645d3d_4 = value_4
        value_6 = local_t2p_l2220_a1cb645d3d_4
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l2220_a1cb645d3d_4
            value_10 = value_9.tag
            value_11 = value_10 == 7
            if value_11:
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Reflect.apply object diagnostics need native inspection", True)
                return value_12
            else:
                pass
            value_13 = local_t2p_l2220_a1cb645d3d_4
            value_14 = value_13.tag
            value_15 = value_14 == 1
            if value_15:
                value_16 = "null"
            else:
                value_17 = local_t2p_l2220_a1cb645d3d_4
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
                value_19 = "a " + value_18
                value_16 = value_19
            local_t2p_l2221_8df52da5c4_19 = value_16
            value_21 = local_t2p_l2220_a1cb645d3d_4
            value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21, True)
            value_23 = "Function.prototype.apply was called on " + value_22
            value_24 = value_23 + ", which is "
            value_25 = local_t2p_l2221_8df52da5c4_19
            value_26 = value_24 + value_25
            value_27 = value_26 + " and not a function"
            value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l2220_a1cb645d3d_4
        value_30 = local_t2p_l2219_71a3c29293_1
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, 1.0, True)
        value_32 = local_t2p_l2219_71a3c29293_1
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_32, 2.0, True)
        value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_33, "Reflect.apply", True)
        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_31, value_34, True)
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb = False
def fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb(state, local_t2p_l2288_a507475d5f_0, local_t2p_l2289_1cf227b0d9_1, local_t2p_l2290_6d1b98ad54_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb"
    if not _by_value:
        local_t2p_l2288_a507475d5f_0 = local_t2p_l2288_a507475d5f_0._value if not local_t2p_l2288_a507475d5f_0._state else local_t2p_l2288_a507475d5f_0.get()
        local_t2p_l2289_1cf227b0d9_1 = local_t2p_l2289_1cf227b0d9_1._value if not local_t2p_l2289_1cf227b0d9_1._state else local_t2p_l2289_1cf227b0d9_1.get()
        local_t2p_l2290_6d1b98ad54_2 = local_t2p_l2290_6d1b98ad54_2._value if not local_t2p_l2290_6d1b98ad54_2._state else local_t2p_l2290_6d1b98ad54_2.get()
    global _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb = True
    try:
        value_4 = local_t2p_l2288_a507475d5f_0
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, "apply", True)
        local_t2p_l2291_f043f8c07b_5 = value_5
        value_7 = local_t2p_l2291_f043f8c07b_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l2292_b2ab7afeb7_9 = value_9
        value_11 = local_t2p_l2291_f043f8c07b_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        local_t2p_l2293_7ff8aea2ec_13 = value_13
        value_15 = local_t2p_l2293_7ff8aea2ec_13
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_15, "apply", True)
        local_t2p_l2294_fa6268923a_16 = value_16
        value_18 = local_t2p_l2294_fa6268923a_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_22 = local_t2p_l2292_b2ab7afeb7_9
            value_23 = local_t2p_l2289_1cf227b0d9_1
            value_24 = local_t2p_l2290_6d1b98ad54_2
            value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_22, value_23, value_24, True)
            value_21 = value_25
        else:
            value_26 = local_t2p_l2294_fa6268923a_16
            value_27 = local_t2p_l2293_7ff8aea2ec_13
            value_28 = local_t2p_l2292_b2ab7afeb7_9
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l2289_1cf227b0d9_1
            value_31 = _Cell(value_30)
            value_32 = local_t2p_l2290_6d1b98ad54_2
            value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, value_32, True)
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_29, value_31, value_34], 3)
            local_t2p_l2295_2ec9f2604d_35 = _Cell(value_35)
            value_37 = local_t2p_l2295_2ec9f2604d_35
            value_38 = value_37
            value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_26, value_27, value_38, True)
            value_21 = value_39
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2 = False
def fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "slice", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7 = False
def fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "trimLeft", value_3, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88(state, local_t2p_l2438_489e55d1fb_0, local_t2p_l2439_76ef112ef2_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88"
    if not _by_value:
        local_t2p_l2438_489e55d1fb_0 = local_t2p_l2438_489e55d1fb_0._value if not local_t2p_l2438_489e55d1fb_0._state else local_t2p_l2438_489e55d1fb_0.get()
    _leaf_result = None
    value_3 = local_t2p_l2438_489e55d1fb_0
    _leaf_result = value_3
    return _leaf_result

_linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a = False
def fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, local_t2p_l2444_e63c9e0969_0, local_t2p_l2445_cfae4eb089_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a"
    if not _by_value:
        local_t2p_l2444_e63c9e0969_0 = local_t2p_l2444_e63c9e0969_0._value if not local_t2p_l2444_e63c9e0969_0._state else local_t2p_l2444_e63c9e0969_0.get()
        local_t2p_l2445_cfae4eb089_1 = local_t2p_l2445_cfae4eb089_1._value if not local_t2p_l2445_cfae4eb089_1._state else local_t2p_l2445_cfae4eb089_1.get()
    global _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2446_64ab0a8afa_3 = value_3
        value_5 = local_t2p_l2446_64ab0a8afa_3
        value_6 = local_t2p_l2444_e63c9e0969_0
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "value", value_6, True)
        value_8 = local_t2p_l2446_64ab0a8afa_3
        value_9 = local_t2p_l2445_cfae4eb089_1
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "done", value_11, True)
        value_13 = local_t2p_l2446_64ab0a8afa_3
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02 = False
def fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, local_t2p_l2492_b9faeb7ac9_0, local_t2p_l2493_7c5d8d9b30_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02"
    if not _by_value:
        local_t2p_l2492_b9faeb7ac9_0 = local_t2p_l2492_b9faeb7ac9_0._value if not local_t2p_l2492_b9faeb7ac9_0._state else local_t2p_l2492_b9faeb7ac9_0.get()
        local_t2p_l2493_7c5d8d9b30_1 = local_t2p_l2493_7c5d8d9b30_1._value if not local_t2p_l2493_7c5d8d9b30_1._state else local_t2p_l2493_7c5d8d9b30_1.get()
    global _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02 = True
    try:
        value_3 = local_t2p_l2492_b9faeb7ac9_0
        value_4 = local_t2p_l2493_7c5d8d9b30_1
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384(state, value_3, value_4, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5 = False
def fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, local_t2p_l2686_8b4b91ee4f_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5"
    if not _by_value:
        local_t2p_l2686_8b4b91ee4f_0 = local_t2p_l2686_8b4b91ee4f_0._value if not local_t2p_l2686_8b4b91ee4f_0._state else local_t2p_l2686_8b4b91ee4f_0.get()
    global _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5 = True
    try:
        value_2 = local_t2p_l2686_8b4b91ee4f_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l2686_8b4b91ee4f_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 == 17
            value_5 = value_11
        if value_5:
            value_12 = local_t2p_l2686_8b4b91ee4f_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
            if value_15.tag != 17:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            return value_16
        else:
            pass
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: the continuation slot holds no async context frame", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3 = False
def fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3(state, local_t2p_l2713_4d73d1a0a8_0, local_t2p_l2714_5f09b40455_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3"
    if not _by_value:
        local_t2p_l2713_4d73d1a0a8_0 = local_t2p_l2713_4d73d1a0a8_0._value if not local_t2p_l2713_4d73d1a0a8_0._state else local_t2p_l2713_4d73d1a0a8_0.get()
    global _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3 = True
    try:
        value_3 = local_t2p_l2713_4d73d1a0a8_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "size", True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907 = False
def fn_t2p_rt_core_ts_mapForEach_310782____a131563907(state, local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapForEach_310782____a131563907"
    if not _by_value:
        local_t2p_l2715_8533fecfc4_0 = local_t2p_l2715_8533fecfc4_0._value if not local_t2p_l2715_8533fecfc4_0._state else local_t2p_l2715_8533fecfc4_0.get()
        local_t2p_l2716_054f26c0c1_1 = local_t2p_l2716_054f26c0c1_1._value if not local_t2p_l2716_054f26c0c1_1._state else local_t2p_l2716_054f26c0c1_1.get()
    global _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907 = True
    try:
        value_3 = local_t2p_l2715_8533fecfc4_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "forEach", True)
        local_t2p_l2717_54581630c9_4 = value_4
        value_6 = local_t2p_l2716_054f26c0c1_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l2718_f163cd2b53_7 = value_7
        value_9 = local_t2p_l2718_f163cd2b53_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l2716_054f26c0c1_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l2719_2e5d3ec7e6_12 = value_12
        local_t2p_l2720_85a5ab0bdf_13 = 0.0
        while True:
            value_15 = local_t2p_l2720_85a5ab0bdf_13
            value_16 = local_t2p_l2717_54581630c9_4
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_15 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l2717_54581630c9_4
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l2720_85a5ab0bdf_13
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
                if value_32:
                    value_33 = local_t2p_l2718_f163cd2b53_7
                    value_34 = local_t2p_l2719_2e5d3ec7e6_12
                    value_35 = local_t2p_l2717_54581630c9_4
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = local_t2p_l2720_85a5ab0bdf_13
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
                    value_43 = _Cell(value_42)
                    value_44 = local_t2p_l2717_54581630c9_4
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l2720_85a5ab0bdf_13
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
                    value_52 = _Cell(value_51)
                    value_53 = local_t2p_l2715_8533fecfc4_0
                    value_54 = _Cell(value_53)
                    value_55 = _Vector([value_43, value_52, value_54], 3)
                    local_t2p_l2721_d5b2e90a01_55 = _Cell(value_55)
                    value_57 = local_t2p_l2721_d5b2e90a01_55
                    value_58 = value_57
                    value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_34, value_58, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l2720_85a5ab0bdf_13
                value_61 = value_60 + 1.0
                local_t2p_l2720_85a5ab0bdf_13 = value_61
            except _Continue:
                continue
            except _Break:
                break
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc = False
def fn_t2p_rt_core_ts_setHas_311934____53acb0adfc(state, local_t2p_l2731_31cfe86c7f_0, local_t2p_l2732_79cec42f0e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setHas_311934____53acb0adfc"
    if not _by_value:
        local_t2p_l2731_31cfe86c7f_0 = local_t2p_l2731_31cfe86c7f_0._value if not local_t2p_l2731_31cfe86c7f_0._state else local_t2p_l2731_31cfe86c7f_0.get()
        local_t2p_l2732_79cec42f0e_1 = local_t2p_l2732_79cec42f0e_1._value if not local_t2p_l2732_79cec42f0e_1._state else local_t2p_l2732_79cec42f0e_1.get()
    global _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc = True
    try:
        value_3 = local_t2p_l2731_31cfe86c7f_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "has", True)
        value_5 = local_t2p_l2732_79cec42f0e_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_4, value_6, True)
        value_8 = value_7 >= 0.0
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029 = False
def fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029(state, local_t2p_l2894_69d91519a4_0, local_t2p_l2895_343d458a8a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029"
    if not _by_value:
        local_t2p_l2894_69d91519a4_0 = local_t2p_l2894_69d91519a4_0._value if not local_t2p_l2894_69d91519a4_0._state else local_t2p_l2894_69d91519a4_0.get()
    global _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l2894_69d91519a4_0
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l2896_f91db88369_7 = _Cell(value_7)
        value_9 = local_t2p_l2896_f91db88369_7
        value_10 = value_9
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_4, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f = False
def fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f(state, local_t2p_l3042_efd38612e3_0, local_t2p_l3043_9c24a53cc0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f"
    if not _by_value:
        local_t2p_l3043_9c24a53cc0_1 = local_t2p_l3043_9c24a53cc0_1._value if not local_t2p_l3043_9c24a53cc0_1._state else local_t2p_l3043_9c24a53cc0_1.get()
    global _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f = True
    try:
        value_3 = local_t2p_l3043_9c24a53cc0_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, value_4, False, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2 = False
def fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2(state, local_t2p_l3324_37eb72f12d_0, local_t2p_l3325_9e6930b6bb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2"
    if not _by_value:
        local_t2p_l3325_9e6930b6bb_1 = local_t2p_l3325_9e6930b6bb_1._value if not local_t2p_l3325_9e6930b6bb_1._state else local_t2p_l3325_9e6930b6bb_1.get()
    global _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2 = True
    try:
        value_3 = local_t2p_l3325_9e6930b6bb_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_4, True)
        local_t2p_l3326_d331f9726f_5 = value_5
        value_7 = local_t2p_l3325_9e6930b6bb_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        value_9 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_8, True)
        local_t2p_l3327_91aa1147b3_9 = value_9
        value_11 = local_t2p_l3327_91aa1147b3_9
        if 65536.0 == 0.0:
            value_12 = float('nan')
        else:
            try:
                value_12 = math.fmod(value_11, 65536.0)
            except ValueError:
                value_12 = float('nan')
        local_t2p_l3328_9ad2bfd0f0_12 = value_12
        value_14 = local_t2p_l3326_d331f9726f_5
        if 65536.0 == 0.0:
            value_15 = float('nan')
        else:
            try:
                value_15 = math.fmod(value_14, 65536.0)
            except ValueError:
                value_15 = float('nan')
        value_16 = local_t2p_l3327_91aa1147b3_9
        value_17 = local_t2p_l3328_9ad2bfd0f0_12
        value_18 = value_16 - value_17
        if 65536.0 == 0.0:
            value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 65536.0))
        else:
            value_19 = value_18 / 65536.0
        value_20 = value_15 * value_19
        if 65536.0 == 0.0:
            value_21 = float('nan')
        else:
            try:
                value_21 = math.fmod(value_20, 65536.0)
            except ValueError:
                value_21 = float('nan')
        value_22 = value_21 * 65536.0
        value_23 = local_t2p_l3326_d331f9726f_5
        value_24 = local_t2p_l3328_9ad2bfd0f0_12
        value_25 = value_23 * value_24
        value_26 = value_22 + value_25
        if 4294967296.0 == 0.0:
            value_27 = float('nan')
        else:
            try:
                value_27 = math.fmod(value_26, 4294967296.0)
            except ValueError:
                value_27 = float('nan')
        local_t2p_l3329_6352c0c9cb_27 = value_27
        value_29 = local_t2p_l3329_6352c0c9cb_27
        value_30 = value_29 >= 2147483648.0
        if value_30:
            value_32 = local_t2p_l3329_6352c0c9cb_27
            value_33 = value_32 - 4294967296.0
            value_31 = value_33
        else:
            value_34 = local_t2p_l3329_6352c0c9cb_27
            value_31 = value_34
        value_35 = value_31
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e = False
def fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, local_t2p_l3352_6ac09cb387_0, local_t2p_l3353_2216a74225_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_productParts_382515____05b2ced19e"
    if not _by_value:
        local_t2p_l3352_6ac09cb387_0 = local_t2p_l3352_6ac09cb387_0._value if not local_t2p_l3352_6ac09cb387_0._state else local_t2p_l3352_6ac09cb387_0.get()
        local_t2p_l3353_2216a74225_1 = local_t2p_l3353_2216a74225_1._value if not local_t2p_l3353_2216a74225_1._state else local_t2p_l3353_2216a74225_1.get()
    global _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e = True
    try:
        value_3 = local_t2p_l3352_6ac09cb387_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        local_t2p_l3354_ea9d3c9293_5 = value_5
        value_7 = local_t2p_l3353_2216a74225_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l3355_5d9054c667_9 = value_9
        value_11 = local_t2p_l3354_ea9d3c9293_5
        value_12 = local_t2p_l3355_5d9054c667_9
        value_13 = value_11 * value_12
        local_t2p_l3356_34d34071fc_13 = value_13
        value_15 = local_t2p_l3354_ea9d3c9293_5
        value_16 = value_15 * 134217729.0
        local_t2p_l3357_685f156751_16 = value_16
        value_18 = local_t2p_l3355_5d9054c667_9
        value_19 = value_18 * 134217729.0
        local_t2p_l3358_55690b623f_19 = value_19
        value_21 = local_t2p_l3357_685f156751_16
        value_22 = local_t2p_l3357_685f156751_16
        value_23 = local_t2p_l3354_ea9d3c9293_5
        value_24 = value_22 - value_23
        value_25 = value_21 - value_24
        local_t2p_l3359_d84bfcad38_25 = value_25
        value_27 = local_t2p_l3358_55690b623f_19
        value_28 = local_t2p_l3358_55690b623f_19
        value_29 = local_t2p_l3355_5d9054c667_9
        value_30 = value_28 - value_29
        value_31 = value_27 - value_30
        local_t2p_l3360_c1c6c3d2ea_31 = value_31
        value_33 = local_t2p_l3354_ea9d3c9293_5
        value_34 = local_t2p_l3359_d84bfcad38_25
        value_35 = value_33 - value_34
        local_t2p_l3361_8882c635ea_35 = value_35
        value_37 = local_t2p_l3355_5d9054c667_9
        value_38 = local_t2p_l3360_c1c6c3d2ea_31
        value_39 = value_37 - value_38
        local_t2p_l3362_08d795fbff_39 = value_39
        value_41 = local_t2p_l3359_d84bfcad38_25
        value_42 = local_t2p_l3360_c1c6c3d2ea_31
        value_43 = value_41 * value_42
        value_44 = local_t2p_l3356_34d34071fc_13
        value_45 = value_43 - value_44
        value_46 = local_t2p_l3359_d84bfcad38_25
        value_47 = local_t2p_l3362_08d795fbff_39
        value_48 = value_46 * value_47
        value_49 = value_45 + value_48
        value_50 = local_t2p_l3361_8882c635ea_35
        value_51 = local_t2p_l3360_c1c6c3d2ea_31
        value_52 = value_50 * value_51
        value_53 = value_49 + value_52
        value_54 = local_t2p_l3361_8882c635ea_35
        value_55 = local_t2p_l3362_08d795fbff_39
        value_56 = value_54 * value_55
        value_57 = value_53 + value_56
        local_t2p_l3363_e13e180e3d_57 = value_57
        value_59 = local_t2p_l3356_34d34071fc_13
        value_60 = local_t2p_l3363_e13e180e3d_57
        value_61 = local_t2p_l3352_6ac09cb387_0
        if value_61 is None:
            raise PortableFault(1, None)
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
        value_64 = local_t2p_l3355_5d9054c667_9
        value_65 = value_63 * value_64
        value_66 = local_t2p_l3354_ea9d3c9293_5
        value_67 = local_t2p_l3353_2216a74225_1
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
        value_70 = value_66 * value_69
        value_71 = value_65 + value_70
        value_72 = value_60 + value_71
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_59, value_72, True)
        return value_73
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a = False
def fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, local_t2p_l3364_5f23bf9acb_0, local_t2p_l3365_7063b1b2c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a"
    if not _by_value:
        local_t2p_l3364_5f23bf9acb_0 = local_t2p_l3364_5f23bf9acb_0._value if not local_t2p_l3364_5f23bf9acb_0._state else local_t2p_l3364_5f23bf9acb_0.get()
        local_t2p_l3365_7063b1b2c3_1 = local_t2p_l3365_7063b1b2c3_1._value if not local_t2p_l3365_7063b1b2c3_1._state else local_t2p_l3365_7063b1b2c3_1.get()
    global _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a = True
    try:
        value_3 = local_t2p_l3364_5f23bf9acb_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l3365_7063b1b2c3_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 == 0.0:
            value_9 = float('nan') if value_5 == 0.0 or math.isnan(value_5) else math.copysign(float('inf'), value_5 * math.copysign(1.0, value_8))
        else:
            value_9 = value_5 / value_8
        local_t2p_l3366_581440afe5_9 = value_9
        value_11 = local_t2p_l3364_5f23bf9acb_0
        value_12 = local_t2p_l3366_581440afe5_9
        value_13 = -(value_12)
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_13, True)
        value_15 = local_t2p_l3365_7063b1b2c3_1
        value_16 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_14, value_15, True)
        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_11, value_16, True)
        local_t2p_l3367_be212fd8c5_17 = value_17
        value_19 = local_t2p_l3366_581440afe5_9
        value_20 = local_t2p_l3367_be212fd8c5_17
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = local_t2p_l3365_7063b1b2c3_1
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        if value_25 == 0.0:
            value_26 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, value_25))
        else:
            value_26 = value_22 / value_25
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_19, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312 = False
def fn_t2p_rt_core_ts_positivePower_384355____58cd984312(state, local_t2p_l3385_0b80a254b6_0, local_t2p_l3386_3f66ed46ab_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_positivePower_384355____58cd984312"
    if not _by_value:
        local_t2p_l3385_0b80a254b6_0 = local_t2p_l3385_0b80a254b6_0._value if not local_t2p_l3385_0b80a254b6_0._state else local_t2p_l3385_0b80a254b6_0.get()
        local_t2p_l3386_3f66ed46ab_1 = local_t2p_l3386_3f66ed46ab_1._value if not local_t2p_l3386_3f66ed46ab_1._state else local_t2p_l3386_3f66ed46ab_1.get()
    global _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312, unit_192377749bcf, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312 = True
    try:
        value_3 = local_t2p_l3386_3f66ed46ab_1
        value_4 = value_3 == 0.5
        if value_4:
            value_5 = local_t2p_l3385_0b80a254b6_0
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l3386_3f66ed46ab_1
        value_8 = value_7 == 1.0
        if value_8:
            value_9 = local_t2p_l3385_0b80a254b6_0
            return value_9
        else:
            pass
        value_10 = local_t2p_l3386_3f66ed46ab_1
        value_11 = value_10 == 2.0
        if value_11:
            value_12 = local_t2p_l3385_0b80a254b6_0
            value_13 = local_t2p_l3385_0b80a254b6_0
            value_14 = value_12 * value_13
            return value_14
        else:
            pass
        value_15 = local_t2p_l3385_0b80a254b6_0
        if 1.0 == 0.0:
            value_16 = float('nan')
        else:
            try:
                value_16 = math.fmod(value_15, 1.0)
            except ValueError:
                value_16 = float('nan')
        value_17 = value_16 == 0.0
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l3386_3f66ed46ab_1
            value_20 = value_19 > 0.0
            value_18 = value_20
        value_21 = value_18
        if value_18:
            value_22 = local_t2p_l3386_3f66ed46ab_1
            value_23 = value_22 <= 53.0
            value_21 = value_23
        value_24 = value_21
        if value_21:
            value_25 = local_t2p_l3386_3f66ed46ab_1
            if 1.0 == 0.0:
                value_26 = float('nan')
            else:
                try:
                    value_26 = math.fmod(value_25, 1.0)
                except ValueError:
                    value_26 = float('nan')
            value_27 = value_26 == 0.0
            value_24 = value_27
        if value_24:
            local_t2p_l3387_ae16cd964f_27 = 1.0
            local_t2p_l3388_65cb7297a8_28 = 0.0
            while True:
                value_30 = local_t2p_l3388_65cb7297a8_28
                value_31 = local_t2p_l3386_3f66ed46ab_1
                value_32 = value_30 < value_31
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l3387_ae16cd964f_27
                    value_35 = value_34 < 9007199254740992.0
                    value_33 = value_35
                value_36 = value_33
                if not value_36:
                    break
                try:
                    value_37 = local_t2p_l3387_ae16cd964f_27
                    value_38 = local_t2p_l3385_0b80a254b6_0
                    value_39 = value_37 * value_38
                    local_t2p_l3387_ae16cd964f_27 = value_39
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_40 = local_t2p_l3388_65cb7297a8_28
                    value_41 = value_40 + 1.0
                    local_t2p_l3388_65cb7297a8_28 = value_41
                except _Continue:
                    continue
                except _Break:
                    break
            value_42 = local_t2p_l3387_ae16cd964f_27
            value_43 = value_42 < 9007199254740992.0
            if value_43:
                value_44 = local_t2p_l3387_ae16cd964f_27
                return value_44
            else:
                pass
        else:
            pass
        value_45 = local_t2p_l3386_3f66ed46ab_1
        value_46 = value_45 > 1e20
        value_47 = value_46
        if not value_46:
            value_48 = local_t2p_l3386_3f66ed46ab_1
            value_49 = -(1e20)
            value_50 = value_48 < value_49
            value_47 = value_50
        if value_47:
            value_51 = local_t2p_l3385_0b80a254b6_0
            value_52 = value_51 > 1.0
            value_53 = local_t2p_l3386_3f66ed46ab_1
            value_54 = value_53 > 0.0
            value_55 = value_52 == value_54
            if value_55:
                if 0.0 == 0.0:
                    value_57 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_57 = 1.0 / 0.0
                value_56 = value_57
            else:
                value_56 = 0.0
            return value_56
        else:
            pass
        value_58 = local_t2p_l3386_3f66ed46ab_1
        value_59 = -(1e-22)
        value_60 = value_58 > value_59
        value_61 = value_60
        if value_60:
            value_62 = local_t2p_l3386_3f66ed46ab_1
            value_63 = value_62 < 1e-22
            value_61 = value_63
        if value_61:
            return 1.0
        else:
            pass
        value_64 = local_t2p_l3385_0b80a254b6_0
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, value_64, True)
        value_66 = local_t2p_l3386_3f66ed46ab_1
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_66, True)
        value_68 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_65, value_67, True)
        local_t2p_l3389_fb5bc52b41_68 = value_68
        value_70 = local_t2p_l3389_fb5bc52b41_68
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
        value_73 = value_72 > 710.0
        if value_73:
            if 0.0 == 0.0:
                value_74 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_74 = 1.0 / 0.0
            return value_74
        else:
            pass
        value_75 = local_t2p_l3389_fb5bc52b41_68
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
        value_78 = -(746.0)
        value_79 = value_77 < value_78
        if value_79:
            return 0.0
        else:
            pass
        value_80 = local_t2p_l3389_fb5bc52b41_68
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
        value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
        if value_85 == 0.0:
            value_86 = float('nan') if value_82 == 0.0 or math.isnan(value_82) else math.copysign(float('inf'), value_82 * math.copysign(1.0, value_85))
        else:
            value_86 = value_82 / value_85
        value_87 = local_t2p_l3389_fb5bc52b41_68
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
        value_90 = value_89 < 0.0
        if value_90:
            value_92 = -(0.5)
            value_91 = value_92
        else:
            value_91 = 0.5
        value_93 = value_86 + value_91
        value_94 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_93, True)
        local_t2p_l3390_22cc3b2b6c_94 = value_94
        value_96 = local_t2p_l3389_fb5bc52b41_68
        value_97 = local_t2p_l3390_22cc3b2b6c_94
        value_98 = -(value_97)
        value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_98, True)
        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
        value_101 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_99, value_100, True)
        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_96, value_101, True)
        local_t2p_l3391_4244a32e07_102 = value_102
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, 1.0, True)
        local_t2p_l3392_6f6c32a0a2_104 = _Cell(value_104)
        local_t2p_l3393_5dce145151_105 = 24.0
        while True:
            value_107 = local_t2p_l3393_5dce145151_105
            value_108 = value_107 >= 1.0
            value_109 = value_108
            if not value_109:
                break
            try:
                value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, 1.0, True)
                value_111 = local_t2p_l3391_4244a32e07_102
                value_112 = local_t2p_l3392_6f6c32a0a2_104._value if not local_t2p_l3392_6f6c32a0a2_104._state else local_t2p_l3392_6f6c32a0a2_104.get()
                value_113 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_111, value_112, True)
                value_114 = local_t2p_l3393_5dce145151_105
                value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_114, True)
                value_116 = fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_113, value_115, True)
                value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_110, value_116, True)
                local_t2p_l3392_6f6c32a0a2_104._value = value_117
                local_t2p_l3392_6f6c32a0a2_104._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_118 = local_t2p_l3393_5dce145151_105
                value_119 = value_118 - 1.0
                local_t2p_l3393_5dce145151_105 = value_119
            except _Continue:
                continue
            except _Break:
                break
        value_120 = local_t2p_l3390_22cc3b2b6c_94
        value_121 = value_120 > 1023.0
        if value_121:
            value_122 = local_t2p_l3392_6f6c32a0a2_104._value if not local_t2p_l3392_6f6c32a0a2_104._state else local_t2p_l3392_6f6c32a0a2_104.get()
            if value_122 is None:
                raise PortableFault(1, None)
            value_123 = value_122._value if not value_122._state else value_122.get()
            value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
            value_125 = value_124 * 2.0
            value_126 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, 1023.0, True)
            value_127 = value_125 * value_126
            return value_127
        else:
            pass
        value_128 = local_t2p_l3390_22cc3b2b6c_94
        value_129 = -(1022.0)
        value_130 = value_128 >= value_129
        if value_130:
            value_131 = local_t2p_l3392_6f6c32a0a2_104._value if not local_t2p_l3392_6f6c32a0a2_104._state else local_t2p_l3392_6f6c32a0a2_104.get()
            if value_131 is None:
                raise PortableFault(1, None)
            value_132 = value_131._value if not value_131._state else value_131.get()
            value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
            value_134 = local_t2p_l3390_22cc3b2b6c_94
            value_135 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_134, True)
            value_136 = value_133 * value_135
            return value_136
        else:
            pass
        value_137 = local_t2p_l3392_6f6c32a0a2_104._value if not local_t2p_l3392_6f6c32a0a2_104._state else local_t2p_l3392_6f6c32a0a2_104.get()
        value_138 = local_t2p_l3390_22cc3b2b6c_94
        value_139 = value_138 + 1074.0
        value_140 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_139, True)
        value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_140, True)
        value_142 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_137, value_141, True)
        local_t2p_l3394_baffc59724_142 = value_142
        value_144 = local_t2p_l3394_baffc59724_142
        if value_144 is None:
            raise PortableFault(1, None)
        value_145 = value_144._value if not value_144._state else value_144.get()
        value_146 = (value_145._fields[0].get() if value_145._addressed & (1 << 0) else value_145._fields[0])
        value_147 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_146, True)
        local_t2p_l3395_8038c18e66_147 = value_147
        value_149 = local_t2p_l3394_baffc59724_142
        if value_149 is None:
            raise PortableFault(1, None)
        value_150 = value_149._value if not value_149._state else value_149.get()
        value_151 = (value_150._fields[0].get() if value_150._addressed & (1 << 0) else value_150._fields[0])
        value_152 = local_t2p_l3395_8038c18e66_147
        value_153 = value_151 - value_152
        local_t2p_l3396_14d7c2dad8_153 = value_153
        value_155 = local_t2p_l3396_14d7c2dad8_153
        value_156 = value_155 > 0.5
        value_157 = value_156
        if not value_156:
            value_158 = local_t2p_l3396_14d7c2dad8_153
            value_159 = value_158 == 0.5
            value_160 = value_159
            if value_159:
                value_161 = local_t2p_l3394_baffc59724_142
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                value_164 = value_163 > 0.0
                value_165 = value_164
                if not value_164:
                    value_166 = local_t2p_l3394_baffc59724_142
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166._value if not value_166._state else value_166.get()
                    value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
                    value_169 = value_168 == 0.0
                    value_170 = value_169
                    if value_169:
                        value_171 = local_t2p_l3395_8038c18e66_147
                        if 2.0 == 0.0:
                            value_172 = float('nan')
                        else:
                            try:
                                value_172 = math.fmod(value_171, 2.0)
                            except ValueError:
                                value_172 = float('nan')
                        value_173 = value_172 == 1.0
                        value_170 = value_173
                    value_165 = value_170
                value_160 = value_165
            value_157 = value_160
        local_t2p_l3397_1473bcac19_173 = value_157
        value_175 = local_t2p_l3397_1473bcac19_173
        if value_175:
            value_177 = local_t2p_l3395_8038c18e66_147
            value_178 = value_177 + 1.0
            value_176 = value_178
        else:
            value_179 = local_t2p_l3395_8038c18e66_147
            value_176 = value_179
        value_180 = value_176 * 5e-324
        return value_180
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed = False
def fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed(state, local_t2p_l3448_6dc95846fa_0, local_t2p_l3449_c758abe69d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed"
    if not _by_value:
        local_t2p_l3449_c758abe69d_1 = local_t2p_l3449_c758abe69d_1._value if not local_t2p_l3449_c758abe69d_1._state else local_t2p_l3449_c758abe69d_1.get()
    global _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed = True
    try:
        value_3 = local_t2p_l3449_c758abe69d_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3450_4d56c8ac06_4 = value_4
        value_6 = local_t2p_l3450_4d56c8ac06_4
        value_7 = value_6.tag
        value_8 = value_7 == 3
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3450_4d56c8ac06_4
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_11, True)
            value_9 = value_12
        value_13 = value_9
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b = False
def fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b"
    global _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b, unit_232313f05355, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "parseFloat", 1.0, value_5, True)
            state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8 = False
def fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, local_t2p_l3478_580a49d891_0, local_t2p_l3479_a63f242e84_1, local_t2p_l3480_6338e68385_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8"
    if not _by_value:
        local_t2p_l3478_580a49d891_0 = local_t2p_l3478_580a49d891_0._value if not local_t2p_l3478_580a49d891_0._state else local_t2p_l3478_580a49d891_0.get()
        local_t2p_l3479_a63f242e84_1 = local_t2p_l3479_a63f242e84_1._value if not local_t2p_l3479_a63f242e84_1._state else local_t2p_l3479_a63f242e84_1.get()
        local_t2p_l3480_6338e68385_2 = local_t2p_l3480_6338e68385_2._value if not local_t2p_l3480_6338e68385_2._state else local_t2p_l3480_6338e68385_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8 = True
    try:
        value_4 = local_t2p_l3478_580a49d891_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return True
        else:
            pass
        value_7 = local_t2p_l3478_580a49d891_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        local_t2p_l3481_3b3fd71662_8 = value_8
        value_10 = local_t2p_l3481_3b3fd71662_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
        value_13 = _storage._copy_f170232bf178d6(value_12, False)
        local_t2p_l3482_dd2b0a5e65_13 = value_13
        value_15 = local_t2p_l3482_dd2b0a5e65_13
        value_16 = _storage._read_tag_f170232bf178d6(value_15, None)
        value_17 = value_16 == 1
        if value_17:
            value_18 = local_t2p_l3478_580a49d891_0
            value_19 = local_t2p_l3479_a63f242e84_1
            value_20 = local_t2p_l3480_6338e68385_2
            value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573(state, value_18, value_19, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l3482_dd2b0a5e65_13
        value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
        value_24 = value_23 == 16
        if value_24:
            value_25 = local_t2p_l3482_dd2b0a5e65_13
            if value_25.tag != 16:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[2] if type(value_25._payload) is tuple else value_25._payload[2].get())
            value_27 = local_t2p_l3479_a63f242e84_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_28 = value_26.invoke(value_27)
            return value_28
        else:
            pass
        value_29 = local_t2p_l3482_dd2b0a5e65_13
        value_30 = _storage._read_tag_f170232bf178d6(value_29, None)
        value_31 = value_30 == 33
        if value_31:
            value_32 = local_t2p_l3482_dd2b0a5e65_13
            if value_32.tag != 33:
                raise PortableFault(1, None)
            value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
            value_34 = local_t2p_l3479_a63f242e84_1
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_33, value_34, True)
            local_t2p_l3483_3c1bd7feed_35 = value_35
            value_37 = local_t2p_l3483_3c1bd7feed_35
            value_38 = -(1.0)
            value_39 = value_37 == value_38
            if value_39:
                return True
            else:
                pass
            value_40 = local_t2p_l3483_3c1bd7feed_35
            value_41 = value_40 >= 0.0
            if value_41:
                value_42 = local_t2p_l3480_6338e68385_2
                if value_42:
                    value_43 = local_t2p_l3483_3c1bd7feed_35
                    local_t2p_l3484_e0dc724026_43 = value_43
                    value_45 = local_t2p_l3484_e0dc724026_43
                    value_46 = value_45 == 0.0
                    if value_46:
                        value_47 = "0"
                    else:
                        value_48 = local_t2p_l3484_e0dc724026_43
                        value_49 = _t2p_float_text(value_48, 64, "Decimal")
                        value_47 = value_49
                    value_50 = value_47
                    value_51 = "Cannot delete property '" + value_50
                    value_52 = state.global_t2p_rt_core_ts_jsTypedArrayNames_53184___0170a8f6a2
                    value_52 = value_52._value if not value_52._state else value_52.get()
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l3482_dd2b0a5e65_13
                    if value_54.tag != 33:
                        raise PortableFault(1, None)
                    value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                    value_58 = value_57
                    if math.isnan(value_58):
                        value_58 = 0
                    elif math.isinf(value_58):
                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                    else:
                        value_58 = int(value_58)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    if value_59 < 0 or value_59 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_60 = value_53.cells[value_59]
                    value_60 = value_60._value if not value_60._state else value_60.get()
                    value_61 = value_60 + "]"
                    value_62 = "' of [object " + value_61
                    value_63 = value_51 + value_62
                    value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_63, True)
                else:
                    pass
                return False
            else:
                pass
        else:
            pass
        value_65 = local_t2p_l3482_dd2b0a5e65_13
        value_66 = _storage._read_tag_f170232bf178d6(value_65, None)
        value_67 = value_66 == 30
        value_68 = value_67
        if value_67:
            value_69 = local_t2p_l3479_a63f242e84_1
            value_70 = value_69.tag
            value_71 = value_70 == 4
            value_68 = value_71
        if value_68:
            value_72 = local_t2p_l3482_dd2b0a5e65_13
            if value_72.tag != 30:
                raise PortableFault(1, None)
            value_73 = (value_72._payload[1] if type(value_72._payload) is tuple else value_72._payload[1].get())
            value_74 = local_t2p_l3479_a63f242e84_1
            if value_74.tag != 4:
                raise PortableFault(1, None)
            value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
            value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_73, value_75, True)
            value_77 = value_76 < 0.0
            if value_77:
                return True
            else:
                pass
            value_78 = local_t2p_l3480_6338e68385_2
            value_79 = not (value_78)
            if value_79:
                return False
            else:
                pass
            value_80 = local_t2p_l3479_a63f242e84_1
            value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_80, True)
            value_82 = value_81 + "' of [object Module]"
            value_83 = "Cannot delete property '" + value_82
            value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_83, True)
            return False
        else:
            pass
        value_85 = local_t2p_l3482_dd2b0a5e65_13
        value_86 = _storage._read_tag_f170232bf178d6(value_85, None)
        value_87 = value_86 == 3
        value_88 = value_87
        if value_87:
            value_89 = local_t2p_l3479_a63f242e84_1
            value_90 = value_89.tag
            value_91 = value_90 == 4
            value_88 = value_91
        if value_88:
            value_92 = local_t2p_l3479_a63f242e84_1
            if value_92.tag != 4:
                raise PortableFault(1, None)
            value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
            value_94 = value_93 == "length"
            if value_94:
                value_95 = local_t2p_l3480_6338e68385_2
                if value_95:
                    value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot delete property 'length' of [object Array]", True)
                else:
                    pass
                return False
            else:
                pass
            value_97 = local_t2p_l3479_a63f242e84_1
            if value_97.tag != 4:
                raise PortableFault(1, None)
            value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
            value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_98, True)
            local_t2p_l3485_8a50f1b1b8_99 = value_99
            value_101 = local_t2p_l3485_8a50f1b1b8_99
            value_102 = value_101 >= 0.0
            value_103 = value_102
            if value_102:
                value_104 = local_t2p_l3485_8a50f1b1b8_99
                value_105 = local_t2p_l3482_dd2b0a5e65_13
                if value_105.tag != 3:
                    raise PortableFault(1, None)
                value_106 = (value_105._payload[0] if type(value_105._payload) is tuple else value_105._payload[0].get())
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = len(value_107.cells)
                value_109 = int(value_108) & ((1 << 64) - 1)
                value_110 = float(value_109)
                value_111 = value_104 < value_110
                value_103 = value_111
            value_112 = value_103
            if value_103:
                value_113 = local_t2p_l3482_dd2b0a5e65_13
                if value_113.tag != 3:
                    raise PortableFault(1, None)
                value_114 = (value_113._payload[1] if type(value_113._payload) is tuple else value_113._payload[1].get())
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l3485_8a50f1b1b8_99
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
                value_112 = value_119
            if value_112:
                value_120 = local_t2p_l3482_dd2b0a5e65_13
                if value_120.tag != 3:
                    raise PortableFault(1, None)
                value_121 = (value_120._payload[2] if type(value_120._payload) is tuple else value_120._payload[2].get())
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_123 = (value_122._fields[3].get() if value_122._addressed & (1 << 3) else value_122._fields[3])
                if value_123:
                    value_124 = local_t2p_l3480_6338e68385_2
                    if value_124:
                        value_125 = local_t2p_l3485_8a50f1b1b8_99
                        local_t2p_l3486_cfc5e0bb64_125 = value_125
                        value_127 = local_t2p_l3486_cfc5e0bb64_125
                        value_128 = value_127 == 0.0
                        if value_128:
                            value_129 = "0"
                        else:
                            value_130 = local_t2p_l3486_cfc5e0bb64_125
                            value_131 = _t2p_float_text(value_130, 64, "Decimal")
                            value_129 = value_131
                        value_132 = value_129
                        value_133 = value_132 + "' of [object Array]"
                        value_134 = "Cannot delete property '" + value_133
                        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_134, True)
                    else:
                        pass
                    return False
                else:
                    pass
                value_136 = None
                try:
                    value_138 = local_t2p_l3482_dd2b0a5e65_13
                    if value_138.tag != 3:
                        raise PortableFault(1, None)
                    value_139 = (value_138._payload[1] if type(value_138._payload) is tuple else value_138._payload[1].get())
                    if value_139 is None:
                        raise PortableFault(1, None)
                    value_140 = value_139._value if not value_139._state else value_139.get()
                    value_137 = value_140
                except PortableFault as value_141:
                    value_136 = value_141
                    value_137 = None
                value_142 = local_t2p_l3485_8a50f1b1b8_99
                value_143 = value_142
                if math.isnan(value_143):
                    value_143 = 0
                elif math.isinf(value_143):
                    value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                else:
                    value_143 = int(value_143)
                value_144 = int(value_143) & ((1 << 64) - 1)
                if value_136 is not None:
                    raise value_136
                if value_144 < 0 or value_144 >= len(value_137.cells):
                    raise PortableFault(1, None)
                value_137.cells[value_144].value = False
                value_145 = None
                try:
                    value_147 = local_t2p_l3482_dd2b0a5e65_13
                    if value_147.tag != 3:
                        raise PortableFault(1, None)
                    value_148 = (value_147._payload[0] if type(value_147._payload) is tuple else value_147._payload[0].get())
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_146 = value_149
                except PortableFault as value_150:
                    value_145 = value_150
                    value_146 = None
                value_151 = local_t2p_l3485_8a50f1b1b8_99
                value_152 = value_151
                if math.isnan(value_152):
                    value_152 = 0
                elif math.isinf(value_152):
                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                else:
                    value_152 = int(value_152)
                value_153 = int(value_152) & ((1 << 64) - 1)
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_145 is not None:
                    raise value_145
                if value_153 < 0 or value_153 >= len(value_146.cells):
                    raise PortableFault(1, None)
                value_146.cells[value_153].value = value_154
                value_155 = None
                try:
                    value_157 = local_t2p_l3482_dd2b0a5e65_13
                    if value_157.tag != 3:
                        raise PortableFault(1, None)
                    value_158 = (value_157._payload[2] if type(value_157._payload) is tuple else value_157._payload[2].get())
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158._value if not value_158._state else value_158.get()
                    value_156 = value_159
                except PortableFault as value_160:
                    value_155 = value_160
                    value_156 = None
                if value_155 is not None:
                    raise value_155
                value_156._cell(1).value = False
                return True
            else:
                pass
        else:
            pass
        value_161 = local_t2p_l3481_3b3fd71662_8
        value_162 = local_t2p_l3479_a63f242e84_1
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_161, value_162, True)
        local_t2p_l3487_0ae059df84_163 = value_163
        value_165 = local_t2p_l3487_0ae059df84_163
        value_166 = value_165 < 0.0
        if value_166:
            return True
        else:
            pass
        value_167 = local_t2p_l3481_3b3fd71662_8
        if value_167 is None:
            raise PortableFault(1, None)
        value_168 = value_167._value if not value_167._state else value_167.get()
        value_169 = (value_168._fields[3].get() if value_168._addressed & (1 << 3) else value_168._fields[3])
        if value_169 is None:
            raise PortableFault(1, None)
        value_170 = value_169._value if not value_169._state else value_169.get()
        value_171 = local_t2p_l3487_0ae059df84_163
        value_172 = value_171
        if math.isnan(value_172):
            value_172 = 0
        elif math.isinf(value_172):
            value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
        else:
            value_172 = int(value_172)
        value_173 = int(value_172) & ((1 << 64) - 1)
        if value_173 < 0 or value_173 >= len(value_170.cells):
            raise PortableFault(1, None)
        value_174 = value_170.cells[value_173]
        value_174 = value_174._value if not value_174._state else value_174.get()
        if value_174 is None:
            raise PortableFault(1, None)
        value_175 = value_174._value if not value_174._state else value_174.get()
        value_176 = (value_175._fields[7].get() if value_175._addressed & (1 << 7) else value_175._fields[7])
        value_177 = not (value_176)
        if value_177:
            value_178 = local_t2p_l3480_6338e68385_2
            value_179 = not (value_178)
            if value_179:
                return False
            else:
                pass
            value_180 = local_t2p_l3479_a63f242e84_1
            value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_180, True)
            value_182 = "Cannot delete property '" + value_181
            value_183 = local_t2p_l3478_580a49d891_0
            value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_183, True)
            value_185 = value_184 + ""
            value_186 = "' of " + value_185
            value_187 = value_182 + value_186
            value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_187, True)
            return False
        else:
            pass
        value_189 = _Vector([], 0)
        local_t2p_l3488_9ce0153910_189 = _Cell(value_189)
        value_191 = local_t2p_l3488_9ce0153910_189
        value_192 = value_191
        local_t2p_l3489_24a0ce6706_192 = value_192
        local_t2p_l3490_7f184011bf_193 = 0.0
        while True:
            value_195 = local_t2p_l3490_7f184011bf_193
            value_196 = local_t2p_l3481_3b3fd71662_8
            if value_196 is None:
                raise PortableFault(1, None)
            value_197 = value_196._value if not value_196._state else value_196.get()
            value_198 = (value_197._fields[3].get() if value_197._addressed & (1 << 3) else value_197._fields[3])
            if value_198 is None:
                raise PortableFault(1, None)
            value_199 = value_198._value if not value_198._state else value_198.get()
            value_200 = len(value_199.cells)
            value_201 = int(value_200) & ((1 << 64) - 1)
            value_202 = float(value_201)
            value_203 = value_195 < value_202
            value_204 = value_203
            if not value_204:
                break
            try:
                value_205 = local_t2p_l3490_7f184011bf_193
                value_206 = local_t2p_l3487_0ae059df84_163
                value_207 = value_205 != value_206
                if value_207:
                    value_208 = local_t2p_l3489_24a0ce6706_192
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_210 = local_t2p_l3481_3b3fd71662_8
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210._value if not value_210._state else value_210.get()
                    value_212 = (value_211._fields[3].get() if value_211._addressed & (1 << 3) else value_211._fields[3])
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212._value if not value_212._state else value_212.get()
                    value_214 = local_t2p_l3490_7f184011bf_193
                    value_215 = value_214
                    if math.isnan(value_215):
                        value_215 = 0
                    elif math.isinf(value_215):
                        value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                    else:
                        value_215 = int(value_215)
                    value_216 = int(value_215) & ((1 << 64) - 1)
                    if value_216 < 0 or value_216 >= len(value_213.cells):
                        raise PortableFault(1, None)
                    value_217 = value_213.cells[value_216]
                    value_217 = value_217._value if not value_217._state else value_217.get()
                    value_218 = value_209.capacity
                    try:
                        value_209.cells.append(_Cell(value_217))
                        value_219 = len(value_209.cells)
                        value_209.capacity = value_218 if value_219 <= value_218 else max(value_219, max(1, value_218 * 2))
                        if value_209.capacity != value_218:
                            value_209.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_220 = local_t2p_l3490_7f184011bf_193
                value_221 = value_220 + 1.0
                local_t2p_l3490_7f184011bf_193 = value_221
            except _Continue:
                continue
            except _Break:
                break
        value_222 = local_t2p_l3481_3b3fd71662_8
        value_223 = local_t2p_l3489_24a0ce6706_192
        value_224 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_222, value_223, True)
        value_225 = local_t2p_l3479_a63f242e84_1
        value_226 = value_225.tag
        value_227 = value_226 == 4
        if value_227:
            value_228 = local_t2p_l3481_3b3fd71662_8
            value_229 = local_t2p_l3479_a63f242e84_1
            if value_229.tag != 4:
                raise PortableFault(1, None)
            value_230 = (value_229._payload[0] if type(value_229._payload) is tuple else value_229._payload[0].get())
            value_231 = fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_228, value_230, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b = False
def fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, local_t2p_l3501_7d55688a56_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b"
    if not _by_value:
        local_t2p_l3501_7d55688a56_0 = local_t2p_l3501_7d55688a56_0._value if not local_t2p_l3501_7d55688a56_0._state else local_t2p_l3501_7d55688a56_0.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b = True
    try:
        value_2 = local_t2p_l3501_7d55688a56_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3501_7d55688a56_0
            value_7 = value_6.tag
            value_8 = value_7 == 1
            value_5 = value_8
        if value_5:
            value_9 = local_t2p_l3501_7d55688a56_0
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
            value_11 = "Cannot destructure '" + value_10
            value_12 = local_t2p_l3501_7d55688a56_0
            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_12, True)
            value_14 = value_13 + "."
            value_15 = "' as it is " + value_14
            value_16 = value_11 + value_15
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l3501_7d55688a56_0
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9 = False
def fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, local_t2p_l3524_05413d4bbe_0, local_t2p_l3525_593b4fd010_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9"
    if not _by_value:
        local_t2p_l3524_05413d4bbe_0 = local_t2p_l3524_05413d4bbe_0._value if not local_t2p_l3524_05413d4bbe_0._state else local_t2p_l3524_05413d4bbe_0.get()
        local_t2p_l3525_593b4fd010_1 = local_t2p_l3525_593b4fd010_1._value if not local_t2p_l3525_593b4fd010_1._state else local_t2p_l3525_593b4fd010_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9 = True
    try:
        value_3 = local_t2p_l3524_05413d4bbe_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_3, True)
        local_t2p_l3526_27624fa03f_4 = value_4
        while True:
            value_6 = local_t2p_l3526_27624fa03f_4
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = not (value_8)
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l3526_27624fa03f_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = local_t2p_l3525_593b4fd010_1
                value_15 = value_13 < value_14
                value_10 = value_15
            value_16 = value_10
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3526_27624fa03f_4
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l3526_27624fa03f_4
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_19, value_22, True)
                local_t2p_l3527_7d4eef1602_23 = value_23
                value_25 = local_t2p_l3527_7d4eef1602_23
                value_26 = value_25 < 0.0
                if value_26:
                    value_27 = None
                    try:
                        value_29 = local_t2p_l3526_27624fa03f_4
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_28 = value_30
                    except PortableFault as value_31:
                        value_27 = value_31
                        value_28 = None
                    if value_27 is not None:
                        raise value_27
                    value_28._cell(3).value = True
                else:
                    value_32 = None
                    try:
                        value_34 = local_t2p_l3526_27624fa03f_4
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_33 = value_35
                    except PortableFault as value_36:
                        value_32 = value_36
                        value_33 = None
                    value_37 = local_t2p_l3527_7d4eef1602_23
                    value_38 = value_37 + 1.0
                    if value_32 is not None:
                        raise value_32
                    value_33._cell(1).value = value_38
                    value_39 = None
                    try:
                        value_41 = local_t2p_l3526_27624fa03f_4
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_40 = value_42
                    except PortableFault as value_43:
                        value_39 = value_43
                        value_40 = None
                    value_44 = local_t2p_l3526_27624fa03f_4
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                    value_47 = value_46 + 1.0
                    if value_39 is not None:
                        raise value_39
                    value_40._cell(2).value = value_47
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
        value_48 = local_t2p_l3524_05413d4bbe_0
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_48, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a = False
def fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a(state, local_t2p_l3554_884b109c2d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a"
    if not _by_value:
        local_t2p_l3554_884b109c2d_0 = local_t2p_l3554_884b109c2d_0._value if not local_t2p_l3554_884b109c2d_0._state else local_t2p_l3554_884b109c2d_0.get()
    global _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a = True
    try:
        value_2 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2:
            value_3 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c
            value_3 = value_3._value if not value_3._state else value_3.get()
            value_4 = local_t2p_l3554_884b109c2d_0
            if value_3 is None:
                raise PortableFault(1, None)
            value_5 = value_3.invoke(value_4)
            return value_5
        else:
            pass
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
        value_7 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c
        value_7 = value_7._value if not value_7._state else value_7.get()
        if value_7:
            value_8 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c
            value_8 = value_8._value if not value_8._state else value_8.get()
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8.invoke(False)
            return value_9
        else:
            pass
        value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6(state)
        value_11 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c
        value_11 = value_11._value if not value_11._state else value_11.get()
        if value_11:
            value_12 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c
            value_12 = value_12._value if not value_12._state else value_12.get()
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12.invoke(False)
            return value_13
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161 = False
def fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161"
    global _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        if value_1:
            return None
        else:
            pass
        value_2 = fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a(state, True, True)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, False, True)
        value_4 = state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b
        value_4 = value_4._value if not value_4._state else value_4.get()
        if value_4:
            value_5 = state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270
            value_5 = value_5._value if not value_5._state else value_5.get()
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5.invoke()
        else:
            value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, True, True)
            value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d = False
def fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toString", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824 = False
def fn_t2p_rt_core_ts_t2p_top_408857____1423f38824(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408857____1423f38824"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "valueOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762 = False
def fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "Number.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = False
def fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846(state):
    "Generated function: fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846"
    global _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85 = False
def fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85(state):
    "Generated function: fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85"
    global _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85 = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8(state):
    "Generated function: fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_1 = _Cell(value_1)
        value_3 = local_t2p_l15_c11a0aeb31_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23"
    _leaf_result = None
    _leaf_result = 16777216.0
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57 = False
def fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57 = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa = False
def fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = False
def fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3 = False
def fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3 = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c = False
def fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99 = False
def fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249 = False
def fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249 = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc = False
def fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_409250____26ef966891(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503 = False
def fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
