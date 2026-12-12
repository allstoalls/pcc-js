# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
from pcc_js.runtime.units.compiler import secure_entropy_321df74220 as unit_52c46920150d
from pcc_js.runtime.units.public_source import number_radix_80cf6d72b5 as unit_5e77f2eceb02
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
from pcc_js.runtime.units.public_source import index_1caa50df01 as unit_be0549a9825c
from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
from pcc_js.runtime.units.runtime_source import date_be0a698d8c as unit_e5eebd9d5d41
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep('')
        state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee = _Cell(value_1, True)
        state._global_roots.append(state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee)
        value_2 = _roots.keep(0.0)
        state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3 = _Cell(value_2, True)
        state._global_roots.append(state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3)
        value_3 = _roots.keep('')
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b)
        value_4 = _roots.keep(0.0)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_core_ts_executionScope_1518____db11b10ff8 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_executionScope_1518____db11b10ff8)
        value_6 = _roots.keep(_storage._zero_477cc2338fb90c())
        state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9 = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9)
        value_7 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8)
        value_8 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_typeErrorClassCache_11942_c03ecd0629 = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_typeErrorClassCache_11942_c03ecd0629)
        value_9 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded)
        value_10 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be)
        value_11 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5)
        value_12 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d)
        value_13 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14)
        value_14 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677 = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677)
        value_15 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f)
        value_16 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2 = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2)
        value_17 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd)
        value_18 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3 = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3)
        value_19 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6 = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6)
        value_20 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42)
        value_21 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1 = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1)
        value_22 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b)
        value_23 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d)
        value_24 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde = _Cell(value_24, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde)
        value_25 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5 = _Cell(value_25, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5)
        value_26 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde = _Cell(value_26, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde)
        value_27 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac = _Cell(value_27, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac)
        value_28 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88 = _Cell(value_28, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88)
        value_29 = _roots.keep(None)
        state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab = _Cell(value_29, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab)
        value_30 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76 = _Cell(value_30, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76)
        value_31 = _roots.keep(None)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353 = _Cell(value_31, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353)
        value_32 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e = _Cell(value_32, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e)
        value_33 = _roots.keep(None)
        state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f = _Cell(value_33, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f)
        value_34 = _roots.keep(None)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2 = _Cell(value_34, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2)
        value_35 = _roots.keep(None)
        state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c = _Cell(value_35, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c)
        value_36 = _roots.keep(None)
        state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604 = _Cell(value_36, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604)
        value_37 = _roots.keep(None)
        state.global_t2p_rt_core_ts_nativeAllocators_66913____7e6c855bcd = _Cell(value_37, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_nativeAllocators_66913____7e6c855bcd)
        value_38 = _roots.keep(None)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857 = _Cell(value_38, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857)
        value_39 = _roots.keep(None)
        state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd = _Cell(value_39, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd)
        value_40 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26 = _Cell(value_40, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26)
        value_41 = _roots.keep(None)
        state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214 = _Cell(value_41, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214)
        value_42 = _roots.keep(None)
        state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac = _Cell(value_42, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac)
        value_43 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b = _Cell(value_43, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b)
        value_44 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02 = _Cell(value_44, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02)
        value_45 = _roots.keep(None)
        state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39 = _Cell(value_45, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39)
        value_46 = _roots.keep(None)
        state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503 = _Cell(value_46, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503)
        value_47 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914 = _Cell(value_47, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914)
        value_48 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a = _Cell(value_48, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a)
        value_49 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1 = _Cell(value_49, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1)
        value_50 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677 = _Cell(value_50, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677)
        value_51 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_183933_done____09fc292dd2 = _Cell(value_51, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_183933_done____09fc292dd2)
        value_52 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184016_done____d4af62a3e9 = _Cell(value_52, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184016_done____d4af62a3e9)
        value_53 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184074_done____97d644a237 = _Cell(value_53, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184074_done____97d644a237)
        value_54 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184203_done____3ed9609ee9 = _Cell(value_54, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184203_done____3ed9609ee9)
        value_55 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184377_done____ed868cb601 = _Cell(value_55, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184377_done____ed868cb601)
        value_56 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184466_done____e55c93df8e = _Cell(value_56, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184466_done____e55c93df8e)
        value_57 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184556_done____dc8f14fc4c = _Cell(value_57, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184556_done____dc8f14fc4c)
        value_58 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184659_done____d49374211b = _Cell(value_58, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184659_done____d49374211b)
        value_59 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184765_done____816ca67f92 = _Cell(value_59, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184765_done____816ca67f92)
        value_60 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184868_done____4c42d2f983 = _Cell(value_60, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184868_done____4c42d2f983)
        value_61 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_184983_done____fea4ef8830 = _Cell(value_61, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_184983_done____fea4ef8830)
        value_62 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185067_done____9199a42c72 = _Cell(value_62, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185067_done____9199a42c72)
        value_63 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185105_done____2a172ab3b2 = _Cell(value_63, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185105_done____2a172ab3b2)
        value_64 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185157_done____507fe7c75f = _Cell(value_64, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185157_done____507fe7c75f)
        value_65 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185257_done____d3ca95c06f = _Cell(value_65, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185257_done____d3ca95c06f)
        value_66 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185300_done____525746d12a = _Cell(value_66, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185300_done____525746d12a)
        value_67 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185341_done____12cc0f46c6 = _Cell(value_67, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185341_done____12cc0f46c6)
        value_68 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185390_done____5b1c495a6a = _Cell(value_68, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185390_done____5b1c495a6a)
        value_69 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185435_done____548e0f1df7 = _Cell(value_69, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185435_done____548e0f1df7)
        value_70 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185484_done____13ce3ea769 = _Cell(value_70, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185484_done____13ce3ea769)
        value_71 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185527_done____5ba4674e95 = _Cell(value_71, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185527_done____5ba4674e95)
        value_72 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185578_done____2e04e5f934 = _Cell(value_72, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185578_done____2e04e5f934)
        value_73 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185619_done____80566aae57 = _Cell(value_73, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185619_done____80566aae57)
        value_74 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185666_done____623a719426 = _Cell(value_74, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185666_done____623a719426)
        value_75 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185715_done____de1b326a15 = _Cell(value_75, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185715_done____de1b326a15)
        value_76 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185764_done____7ae8381f8d = _Cell(value_76, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185764_done____7ae8381f8d)
        value_77 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185807_done____39601554d9 = _Cell(value_77, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185807_done____39601554d9)
        value_78 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185852_done____da762c4642 = _Cell(value_78, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185852_done____da762c4642)
        value_79 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185895_done____2b776f1f62 = _Cell(value_79, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185895_done____2b776f1f62)
        value_80 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185948_done____8b5ba092f6 = _Cell(value_80, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185948_done____8b5ba092f6)
        value_81 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_185999_done____830abd8fd5 = _Cell(value_81, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_185999_done____830abd8fd5)
        value_82 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186048_done____2e830b20ff = _Cell(value_82, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186048_done____2e830b20ff)
        value_83 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186093_done____1505513954 = _Cell(value_83, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186093_done____1505513954)
        value_84 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186140_done____52ffd887b6 = _Cell(value_84, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186140_done____52ffd887b6)
        value_85 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186187_done____eb7cb4c26d = _Cell(value_85, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186187_done____eb7cb4c26d)
        value_86 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186234_done____28b9c47c40 = _Cell(value_86, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186234_done____28b9c47c40)
        value_87 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186283_done____00cd22b774 = _Cell(value_87, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186283_done____00cd22b774)
        value_88 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186340_done____a69e3c9aae = _Cell(value_88, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186340_done____a69e3c9aae)
        value_89 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186399_done____6f2a4575f9 = _Cell(value_89, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186399_done____6f2a4575f9)
        value_90 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186440_done____bdf8fc0dc9 = _Cell(value_90, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186440_done____bdf8fc0dc9)
        value_91 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186491_done____e2805a97ca = _Cell(value_91, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186491_done____e2805a97ca)
        value_92 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186550_done____de82828fcd = _Cell(value_92, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186550_done____de82828fcd)
        value_93 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186603_done____1df5feb9c4 = _Cell(value_93, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186603_done____1df5feb9c4)
        value_94 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186660_done____53ecdfd794 = _Cell(value_94, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186660_done____53ecdfd794)
        value_95 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186713_done____c7ed87cc6d = _Cell(value_95, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186713_done____c7ed87cc6d)
        value_96 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186760_done____9f19b000b5 = _Cell(value_96, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186760_done____9f19b000b5)
        value_97 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186815_done____898c86717d = _Cell(value_97, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186815_done____898c86717d)
        value_98 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186864_done____a51ef7821f = _Cell(value_98, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186864_done____a51ef7821f)
        value_99 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186909_done____f528834f42 = _Cell(value_99, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186909_done____f528834f42)
        value_100 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_186964_done____7e4ce58849 = _Cell(value_100, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_186964_done____7e4ce58849)
        value_101 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187015_done____cc5d01bdbb = _Cell(value_101, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187015_done____cc5d01bdbb)
        value_102 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187069_done____978eb3d24d = _Cell(value_102, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187069_done____978eb3d24d)
        value_103 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187122_done____15e622b134 = _Cell(value_103, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187122_done____15e622b134)
        value_104 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187175_done____e7860d6b90 = _Cell(value_104, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187175_done____e7860d6b90)
        value_105 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187224_done____f485652851 = _Cell(value_105, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187224_done____f485652851)
        value_106 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187273_done____0d5a92b846 = _Cell(value_106, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187273_done____0d5a92b846)
        value_107 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187322_done____b36d2deced = _Cell(value_107, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187322_done____b36d2deced)
        value_108 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187369_done____b6fd7b4f97 = _Cell(value_108, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187369_done____b6fd7b4f97)
        value_109 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187420_done____d3397c23e0 = _Cell(value_109, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187420_done____d3397c23e0)
        value_110 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187477_done____e3cb192488 = _Cell(value_110, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187477_done____e3cb192488)
        value_111 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187524_done____68fbd1c17b = _Cell(value_111, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187524_done____68fbd1c17b)
        value_112 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187577_done____8acd83d1ad = _Cell(value_112, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187577_done____8acd83d1ad)
        value_113 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187626_done____61172c399c = _Cell(value_113, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187626_done____61172c399c)
        value_114 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187689_done____a1f1153518 = _Cell(value_114, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187689_done____a1f1153518)
        value_115 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187744_done____6a9021bf2e = _Cell(value_115, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187744_done____6a9021bf2e)
        value_116 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187805_done____e200e0edd8 = _Cell(value_116, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187805_done____e200e0edd8)
        value_117 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187866_done____569140ca8c = _Cell(value_117, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187866_done____569140ca8c)
        value_118 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187925_done____b17a183591 = _Cell(value_118, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187925_done____b17a183591)
        value_119 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_187984_done____a12c34821b = _Cell(value_119, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_187984_done____a12c34821b)
        value_120 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188055_done____51d09be3a7 = _Cell(value_120, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188055_done____51d09be3a7)
        value_121 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188126_done____b8af28488f = _Cell(value_121, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188126_done____b8af28488f)
        value_122 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188179_done____2287f3b23b = _Cell(value_122, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188179_done____2287f3b23b)
        value_123 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188231_done____d0692fea15 = _Cell(value_123, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188231_done____d0692fea15)
        value_124 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188282_done____e207b8de66 = _Cell(value_124, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188282_done____e207b8de66)
        value_125 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188491_done____dca9de14e1 = _Cell(value_125, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188491_done____dca9de14e1)
        value_126 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188571_done____de8168073c = _Cell(value_126, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188571_done____de8168073c)
        value_127 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188649_done____1d017ec5e7 = _Cell(value_127, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188649_done____1d017ec5e7)
        value_128 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_188666_done____14054c3169 = _Cell(value_128, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_188666_done____14054c3169)
        value_129 = _roots.keep(None)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f = _Cell(value_129, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f)
        value_130 = _roots.keep(None)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c = _Cell(value_130, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c)
        value_131 = _roots.keep(None)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87 = _Cell(value_131, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87)
        value_132 = _roots.keep(None)
        state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac = _Cell(value_132, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac)
        value_133 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36 = _Cell(value_133, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36)
        value_134 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37 = _Cell(value_134, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37)
        value_135 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb = _Cell(value_135, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb)
        value_136 = _roots.keep(0.0)
        state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823 = _Cell(value_136, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823)
        value_137 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540 = _Cell(value_137, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540)
        value_138 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba = _Cell(value_138, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba)
        value_139 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8 = _Cell(value_139, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8)
        value_140 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmExit_289004____92f8255da7 = _Cell(value_140, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExit_289004____92f8255da7)
        value_141 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmExitInstalled_289041_bfec1c7be9 = _Cell(value_141, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmExitInstalled_289041_bfec1c7be9)
        value_142 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545 = _Cell(value_142, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545)
        value_143 = _roots.keep(None)
        state.global_t2p_rt_core_ts_realmHostRelease_289148___f57757387d = _Cell(value_143, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostRelease_289148___f57757387d)
        value_144 = _roots.keep(False)
        state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49 = _Cell(value_144, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49)
        value_145 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292550_done____1fe0eb27e0 = _Cell(value_145, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292550_done____1fe0eb27e0)
        value_146 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292651_done____aa4555d864 = _Cell(value_146, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292651_done____aa4555d864)
        value_147 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292669_done____5f9a8dc800 = _Cell(value_147, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292669_done____5f9a8dc800)
        value_148 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292732_done____1cf76959e6 = _Cell(value_148, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292732_done____1cf76959e6)
        value_149 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292799_done____6a26bab511 = _Cell(value_149, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292799_done____6a26bab511)
        value_150 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292860_done____3ff7fdb833 = _Cell(value_150, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292860_done____3ff7fdb833)
        value_151 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292923_done____0c9dfb4c02 = _Cell(value_151, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292923_done____0c9dfb4c02)
        value_152 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_292987_done____263767e230 = _Cell(value_152, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_292987_done____263767e230)
        value_153 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_293049_done____3112c997df = _Cell(value_153, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_293049_done____3112c997df)
        value_154 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_293123_done____29232c27b9 = _Cell(value_154, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_293123_done____29232c27b9)
        value_155 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_293200_done____4177c8d300 = _Cell(value_155, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_293200_done____4177c8d300)
        value_156 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_293261_done____5bde6c8d14 = _Cell(value_156, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_293261_done____5bde6c8d14)
        value_157 = _roots.keep(None)
        state.global_t2p_rt_core_ts_t2p_top_293300_done____163eb465ea = _Cell(value_157, True)
        state._global_roots.append(state.global_t2p_rt_core_ts_t2p_top_293300_done____163eb465ea)
        value_158 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980 = _Cell(value_158, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980)
        value_159 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156 = _Cell(value_159, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156)
        value_160 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76 = _Cell(value_160, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76)
        value_161 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a = _Cell(value_161, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a)
        value_162 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002 = _Cell(value_162, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002)
        value_163 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_1543_done____0144e26508 = _Cell(value_163, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_1543_done____0144e26508)
        value_164 = _roots.keep(None)
        state.global_t2p_rt_promise_ts_t2p_top_22898_done____b2580145d5 = _Cell(value_164, True)
        state._global_roots.append(state.global_t2p_rt_promise_ts_t2p_top_22898_done____b2580145d5)
        value_165 = _roots.keep(None)
        state.global_t2p_rt_host_process_ts_environmentChange_7290217580 = _Cell(value_165, True)
        state._global_roots.append(state.global_t2p_rt_host_process_ts_environmentChange_7290217580)
        value_166 = _roots.keep(False)
        state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd = _Cell(value_166, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd)
        value_167 = _roots.keep(False)
        state.global_t2p_rt_module_ts_entrySelected_1444____f3010ef3ea = _Cell(value_167, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_entrySelected_1444____f3010ef3ea)
        value_168 = _roots.keep(0.0)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a = _Cell(value_168, True)
        state._global_roots.append(state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a)
        value_169 = _roots.keep(None)
        state.global_t2p_rt_module_exports_ts_sources_1761____be5a6626e8 = _Cell(value_169, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_sources_1761____be5a6626e8)
        value_170 = _roots.keep(False)
        state.global_t2p_rt_module_exports_ts_linking_1793____db7574f22e = _Cell(value_170, True)
        state._global_roots.append(state.global_t2p_rt_module_exports_ts_linking_1793____db7574f22e)
        value_171 = _roots.keep(False)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72 = _Cell(value_171, True)
        state._global_roots.append(state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72)
        value_172 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_mapPrototype_857_4f8206b4eb = _Cell(value_172, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_mapPrototype_857_4f8206b4eb)
        value_173 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_setPrototype_862_013a8da103 = _Cell(value_173, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_setPrototype_862_013a8da103)
        value_174 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_c786f0db78 = _Cell(value_174, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapConstruct_c786f0db78)
        value_175 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_841c2dbd44 = _Cell(value_175, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetConstruct_841c2dbd44)
        value_176 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_11339d11d0 = _Cell(value_176, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakMapPrototype_11339d11d0)
        value_177 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_b1eacc9484 = _Cell(value_177, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_weakSetPrototype_b1eacc9484)
        value_178 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_message_clone_ts_baseToString_889_e279a516bc = _Cell(value_178, True)
        state._global_roots.append(state.global_t2p_rt_message_clone_ts_baseToString_889_e279a516bc)
        value_179 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d = _Cell(value_179, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d)
        value_180 = _roots.keep('')
        state.global_t2p_rt_json_ts_hexDigits_10515____a0b7ed68c9 = _Cell(value_180, True)
        state._global_roots.append(state.global_t2p_rt_json_ts_hexDigits_10515____a0b7ed68c9)
        value_181 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4 = _Cell(value_181, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4)
        value_182 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599 = _Cell(value_182, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599)
        value_183 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0 = _Cell(value_183, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0)
        value_184 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_1805_done____1202031422 = _Cell(value_184, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_1805_done____1202031422)
        value_185 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f = _Cell(value_185, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f)
        value_186 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledPrograms_1910___4748943afe = _Cell(value_186, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledPrograms_1910___4748943afe)
        value_187 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_compiledFlags_1955____201c54b8e9 = _Cell(value_187, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_compiledFlags_1955____201c54b8e9)
        value_188 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_caseAliases_1990____e0d30fa291 = _Cell(value_188, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_caseAliases_1990____e0d30fa291)
        value_189 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_regexp_ts_builtinExec_39724____41b817384d = _Cell(value_189, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_builtinExec_39724____41b817384d)
        value_190 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_55561_done____9d2f498b45 = _Cell(value_190, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_55561_done____9d2f498b45)
        value_191 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_55624_done____f499ee4f77 = _Cell(value_191, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_55624_done____f499ee4f77)
        value_192 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_55692_done____9f6a1f455a = _Cell(value_192, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_55692_done____9f6a1f455a)
        value_193 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_55791_done____f09f829ef8 = _Cell(value_193, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_55791_done____f09f829ef8)
        value_194 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_55902_done____f4bf9a8437 = _Cell(value_194, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_55902_done____f4bf9a8437)
        value_195 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56023_done____c99c3c28f6 = _Cell(value_195, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56023_done____c99c3c28f6)
        value_196 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56141_done____13ed788f62 = _Cell(value_196, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56141_done____13ed788f62)
        value_197 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56268_done____19b36484ed = _Cell(value_197, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56268_done____19b36484ed)
        value_198 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56403_done____f313462b8c = _Cell(value_198, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56403_done____f313462b8c)
        value_199 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56536_done____76a860e37f = _Cell(value_199, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56536_done____76a860e37f)
        value_200 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56663_done____830dc2c730 = _Cell(value_200, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56663_done____830dc2c730)
        value_201 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56792_done____a18701bf7c = _Cell(value_201, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56792_done____a18701bf7c)
        value_202 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_56920_done____9a02ff002a = _Cell(value_202, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_56920_done____9a02ff002a)
        value_203 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57055_done____6cf2639b4d = _Cell(value_203, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57055_done____6cf2639b4d)
        value_204 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57193_done____2f1bbca1b2 = _Cell(value_204, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57193_done____2f1bbca1b2)
        value_205 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57308_done____877dcd7ed4 = _Cell(value_205, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57308_done____877dcd7ed4)
        value_206 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57443_done____2a2259f50c = _Cell(value_206, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57443_done____2a2259f50c)
        value_207 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57582_done____1ce88a15d8 = _Cell(value_207, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57582_done____1ce88a15d8)
        value_208 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57730_done____b5ceb946b6 = _Cell(value_208, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57730_done____b5ceb946b6)
        value_209 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_57875_done____52ba033b7c = _Cell(value_209, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_57875_done____52ba033b7c)
        value_210 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_58017_done____89a52f6120 = _Cell(value_210, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_58017_done____89a52f6120)
        value_211 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_58156_done____e014abadf0 = _Cell(value_211, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_58156_done____e014abadf0)
        value_212 = _roots.keep(None)
        state.global_t2p_rt_regexp_ts_t2p_top_58219_done____8069f71bd4 = _Cell(value_212, True)
        state._global_roots.append(state.global_t2p_rt_regexp_ts_t2p_top_58219_done____8069f71bd4)
        value_213 = _roots.keep(None)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be = _Cell(value_213, True)
        state._global_roots.append(state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be)
        value_214 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_date_ts_constructorCache_911____bf144042a8 = _Cell(value_214, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_constructorCache_911____bf144042a8)
        value_215 = _roots.keep(None)
        state.global_t2p_rt_date_ts_weekdays_3661____acb073217a = _Cell(value_215, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_weekdays_3661____acb073217a)
        value_216 = _roots.keep(None)
        state.global_t2p_rt_date_ts_months_3732____dd77a7c903 = _Cell(value_216, True)
        state._global_roots.append(state.global_t2p_rt_date_ts_months_3732____dd77a7c903)
        value_217 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_states_1129____fa886ab8b7 = _Cell(value_217, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_states_1129____fa886ab8b7)
        value_218 = _roots.keep(None)
        state.global_t2p_rt_generator_ts_missingState_1201____0e3ae61f5c = _Cell(value_218, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_missingState_1201____0e3ae61f5c)
        value_219 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_generator_ts_prototypeCache_1320__8e27d45f03 = _Cell(value_219, True)
        state._global_roots.append(state.global_t2p_rt_generator_ts_prototypeCache_1320__8e27d45f03)
        value_220 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e = _Cell(value_220, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e)
        value_221 = _roots.keep(None)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484 = _Cell(value_221, True)
        state._global_roots.append(state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484)
        value_222 = _roots.keep(_storage._zero_286a965f7ec2aa())
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6 = _Cell(value_222, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6)
        value_223 = _roots.keep(0)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68 = _Cell(value_223, True)
        state._global_roots.append(state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68)
        value_224 = unit_5e77f2eceb02.fn_pcc_js_semantics_number_radix_ts_alphabe_40952f6cfc(state)
        state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee.value = value_224
        value_225 = unit_5e77f2eceb02.fn_pcc_js_semantics_number_radix_ts_minimum_029218bc13(state)
        state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3.value = value_225
        value_226 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_7ae0659c9e(state)
        state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b.value = value_226
        value_227 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_t2p_u7432705f7274_843fd8e97f(state)
        state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c.value = value_227
        value_228 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cc1314e180(state)
        _roots.operands[-1].append(value_228)
        state.global_t2p_rt_core_ts_executionScope_1518____db11b10ff8.value = value_228
        value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93f7035f6f(state)
        _roots.operands[-1].append(value_229)
        state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.value = value_229
        value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e(state)
        _roots.operands[-1].append(value_230)
        state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.value = value_230
        value_231 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_456e44bb0c(state)
        _roots.operands[-1].append(value_231)
        state.global_t2p_rt_core_ts_typeErrorClassCache_11942_c03ecd0629.value = value_231
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_af2948c7b5(state)
        _roots.operands[-1].append(value_232)
        state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.value = value_232
        value_233 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_85449336d1(state)
        _roots.operands[-1].append(value_233)
        state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.value = value_233
        value_234 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97(state)
        _roots.operands[-1].append(value_234)
        state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.value = value_234
        value_235 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82(state)
        _roots.operands[-1].append(value_235)
        state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.value = value_235
        value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f910d4ee3d(state)
        _roots.operands[-1].append(value_236)
        state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.value = value_236
        value_237 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013(state)
        _roots.operands[-1].append(value_237)
        state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.value = value_237
        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d80dee6590(state)
        _roots.operands[-1].append(value_238)
        state.global_t2p_rt_core_ts_arrayGlobalCache_12335____7b0dcab44f.value = value_238
        value_239 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a941929bdb(state)
        _roots.operands[-1].append(value_239)
        state.global_t2p_rt_core_ts_mathGlobalCache_12389____ad311b96c2.value = value_239
        value_240 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f(state)
        _roots.operands[-1].append(value_240)
        state.global_t2p_rt_core_ts_numberGlobalCache_12442___114071cdbd.value = value_240
        value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0(state)
        _roots.operands[-1].append(value_241)
        state.global_t2p_rt_core_ts_stringGlobalCache_12497___85ea795ba3.value = value_241
        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e4ce3b347(state)
        _roots.operands[-1].append(value_242)
        state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6.value = value_242
        value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_223f86e322(state)
        _roots.operands[-1].append(value_243)
        state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42.value = value_243
        value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ff6f7c36(state)
        _roots.operands[-1].append(value_244)
        state.global_t2p_rt_core_ts_parseFloatCache_12659____5ce6b913e1.value = value_244
        value_245 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa061ef5ed(state)
        _roots.operands[-1].append(value_245)
        state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b.value = value_245
        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda(state)
        _roots.operands[-1].append(value_246)
        state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d.value = value_246
        value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1204678c94(state)
        _roots.operands[-1].append(value_247)
        state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde.value = value_247
        value_248 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782(state)
        _roots.operands[-1].append(value_248)
        state.global_t2p_rt_core_ts_asyncFunctionConstructorC_2f236bcea5.value = value_248
        value_249 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_edf50427c0(state)
        _roots.operands[-1].append(value_249)
        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_585e243cde.value = value_249
        value_250 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78(state)
        _roots.operands[-1].append(value_250)
        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_ff1389feac.value = value_250
        value_251 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0(state)
        state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88.value = value_251
        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3(state)
        _roots.operands[-1].append(value_252)
        state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.value = value_252
        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd(state)
        _roots.operands[-1].append(value_253)
        state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76.value = value_253
        value_254 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f(state)
        _roots.operands[-1].append(value_254)
        state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.value = value_254
        value_255 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b9b2434c14(state)
        _roots.operands[-1].append(value_255)
        state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.value = value_255
        value_256 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c(state)
        _roots.operands[-1].append(value_256)
        state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.value = value_256
        value_257 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f(state)
        _roots.operands[-1].append(value_257)
        state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2.value = value_257
        value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc2b9f1c06(state)
        _roots.operands[-1].append(value_258)
        state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.value = value_258
        value_259 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5(state)
        _roots.operands[-1].append(value_259)
        state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.value = value_259
        value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0(state)
        _roots.operands[-1].append(value_260)
        state.global_t2p_rt_core_ts_nativeAllocators_66913____7e6c855bcd.value = value_260
        value_261 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367(state)
        _roots.operands[-1].append(value_261)
        state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857.value = value_261
        value_262 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d(state)
        _roots.operands[-1].append(value_262)
        state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.value = value_262
        value_263 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_effbb0f2ce(state)
        _roots.operands[-1].append(value_263)
        state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26.value = value_263
        value_264 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b(state)
        _roots.operands[-1].append(value_264)
        state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214.value = value_264
        value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e43314ed4f(state)
        _roots.operands[-1].append(value_265)
        state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.value = value_265
        value_266 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf9edc28d4(state)
        _roots.operands[-1].append(value_266)
        state.global_t2p_rt_core_ts_symbolGlobalCache_88647___34c99c707b.value = value_266
        value_267 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81f772675d(state)
        _roots.operands[-1].append(value_267)
        state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.value = value_267
        value_268 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_983f08cdc5(state)
        _roots.operands[-1].append(value_268)
        state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.value = value_268
        value_269 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_082294503a(state)
        _roots.operands[-1].append(value_269)
        state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.value = value_269
        value_270 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540(state)
        _roots.operands[-1].append(value_270)
        state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914.value = value_270
        value_271 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f4df3d7b4e(state)
        _roots.operands[-1].append(value_271)
        state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a.value = value_271
        value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6(state)
        _roots.operands[-1].append(value_272)
        state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1.value = value_272
        value_273 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_01b4a8bcdd(state)
        _roots.operands[-1].append(value_273)
        state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677.value = value_273
        value_274 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03edb36536(state)
        state.global_t2p_rt_core_ts_t2p_top_183933_done____09fc292dd2.value = value_274
        value_275 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b(state)
        state.global_t2p_rt_core_ts_t2p_top_184016_done____d4af62a3e9.value = value_275
        value_276 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff(state)
        state.global_t2p_rt_core_ts_t2p_top_184074_done____97d644a237.value = value_276
        value_277 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94(state)
        state.global_t2p_rt_core_ts_t2p_top_184203_done____3ed9609ee9.value = value_277
        value_278 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007(state)
        state.global_t2p_rt_core_ts_t2p_top_184377_done____ed868cb601.value = value_278
        value_279 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1e312a940a(state)
        state.global_t2p_rt_core_ts_t2p_top_184466_done____e55c93df8e.value = value_279
        value_280 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f35f054b26(state)
        state.global_t2p_rt_core_ts_t2p_top_184556_done____dc8f14fc4c.value = value_280
        value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c(state)
        state.global_t2p_rt_core_ts_t2p_top_184659_done____d49374211b.value = value_281
        value_282 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752(state)
        state.global_t2p_rt_core_ts_t2p_top_184765_done____816ca67f92.value = value_282
        value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b260704f(state)
        state.global_t2p_rt_core_ts_t2p_top_184868_done____4c42d2f983.value = value_283
        value_284 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2da9af4872(state)
        state.global_t2p_rt_core_ts_t2p_top_184983_done____fea4ef8830.value = value_284
        value_285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8eb2cb6c43(state)
        state.global_t2p_rt_core_ts_t2p_top_185067_done____9199a42c72.value = value_285
        value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501(state)
        state.global_t2p_rt_core_ts_t2p_top_185105_done____2a172ab3b2.value = value_286
        value_287 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_518c64cff8(state)
        state.global_t2p_rt_core_ts_t2p_top_185157_done____507fe7c75f.value = value_287
        value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38bfd0c2a4(state)
        state.global_t2p_rt_core_ts_t2p_top_185257_done____d3ca95c06f.value = value_288
        value_289 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424(state)
        state.global_t2p_rt_core_ts_t2p_top_185300_done____525746d12a.value = value_289
        value_290 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8acbc0981f(state)
        state.global_t2p_rt_core_ts_t2p_top_185341_done____12cc0f46c6.value = value_290
        value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9(state)
        state.global_t2p_rt_core_ts_t2p_top_185390_done____5b1c495a6a.value = value_291
        value_292 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e18526ee35(state)
        state.global_t2p_rt_core_ts_t2p_top_185435_done____548e0f1df7.value = value_292
        value_293 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925(state)
        state.global_t2p_rt_core_ts_t2p_top_185484_done____13ce3ea769.value = value_293
        value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b(state)
        state.global_t2p_rt_core_ts_t2p_top_185527_done____5ba4674e95.value = value_294
        value_295 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf(state)
        state.global_t2p_rt_core_ts_t2p_top_185578_done____2e04e5f934.value = value_295
        value_296 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_212ad5e0e8(state)
        state.global_t2p_rt_core_ts_t2p_top_185619_done____80566aae57.value = value_296
        value_297 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28(state)
        state.global_t2p_rt_core_ts_t2p_top_185666_done____623a719426.value = value_297
        value_298 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02(state)
        state.global_t2p_rt_core_ts_t2p_top_185715_done____de1b326a15.value = value_298
        value_299 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8(state)
        state.global_t2p_rt_core_ts_t2p_top_185764_done____7ae8381f8d.value = value_299
        value_300 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9641187c09(state)
        state.global_t2p_rt_core_ts_t2p_top_185807_done____39601554d9.value = value_300
        value_301 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6489b01b7a(state)
        state.global_t2p_rt_core_ts_t2p_top_185852_done____da762c4642.value = value_301
        value_302 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9(state)
        state.global_t2p_rt_core_ts_t2p_top_185895_done____2b776f1f62.value = value_302
        value_303 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3(state)
        state.global_t2p_rt_core_ts_t2p_top_185948_done____8b5ba092f6.value = value_303
        value_304 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9(state)
        state.global_t2p_rt_core_ts_t2p_top_185999_done____830abd8fd5.value = value_304
        value_305 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e14f940690(state)
        state.global_t2p_rt_core_ts_t2p_top_186048_done____2e830b20ff.value = value_305
        value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204(state)
        state.global_t2p_rt_core_ts_t2p_top_186093_done____1505513954.value = value_306
        value_307 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98(state)
        state.global_t2p_rt_core_ts_t2p_top_186140_done____52ffd887b6.value = value_307
        value_308 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9(state)
        state.global_t2p_rt_core_ts_t2p_top_186187_done____eb7cb4c26d.value = value_308
        value_309 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25(state)
        state.global_t2p_rt_core_ts_t2p_top_186234_done____28b9c47c40.value = value_309
        value_310 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7713f90fa8(state)
        state.global_t2p_rt_core_ts_t2p_top_186283_done____00cd22b774.value = value_310
        value_311 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_183f419bbc(state)
        state.global_t2p_rt_core_ts_t2p_top_186340_done____a69e3c9aae.value = value_311
        value_312 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8811e9548e(state)
        state.global_t2p_rt_core_ts_t2p_top_186399_done____6f2a4575f9.value = value_312
        value_313 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31(state)
        state.global_t2p_rt_core_ts_t2p_top_186440_done____bdf8fc0dc9.value = value_313
        value_314 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_079f059974(state)
        state.global_t2p_rt_core_ts_t2p_top_186491_done____e2805a97ca.value = value_314
        value_315 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c795e3b51c(state)
        state.global_t2p_rt_core_ts_t2p_top_186550_done____de82828fcd.value = value_315
        value_316 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62(state)
        state.global_t2p_rt_core_ts_t2p_top_186603_done____1df5feb9c4.value = value_316
        value_317 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d6952932(state)
        state.global_t2p_rt_core_ts_t2p_top_186660_done____53ecdfd794.value = value_317
        value_318 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a71b59369c(state)
        state.global_t2p_rt_core_ts_t2p_top_186713_done____c7ed87cc6d.value = value_318
        value_319 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4a616f1114(state)
        state.global_t2p_rt_core_ts_t2p_top_186760_done____9f19b000b5.value = value_319
        value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f(state)
        state.global_t2p_rt_core_ts_t2p_top_186815_done____898c86717d.value = value_320
        value_321 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558(state)
        state.global_t2p_rt_core_ts_t2p_top_186864_done____a51ef7821f.value = value_321
        value_322 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fbc3ae71fb(state)
        state.global_t2p_rt_core_ts_t2p_top_186909_done____f528834f42.value = value_322
        value_323 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3(state)
        state.global_t2p_rt_core_ts_t2p_top_186964_done____7e4ce58849.value = value_323
        value_324 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2(state)
        state.global_t2p_rt_core_ts_t2p_top_187015_done____cc5d01bdbb.value = value_324
        value_325 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396(state)
        state.global_t2p_rt_core_ts_t2p_top_187069_done____978eb3d24d.value = value_325
        value_326 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3deb531b60(state)
        state.global_t2p_rt_core_ts_t2p_top_187122_done____15e622b134.value = value_326
        value_327 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e(state)
        state.global_t2p_rt_core_ts_t2p_top_187175_done____e7860d6b90.value = value_327
        value_328 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb4b9b576d(state)
        state.global_t2p_rt_core_ts_t2p_top_187224_done____f485652851.value = value_328
        value_329 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649(state)
        state.global_t2p_rt_core_ts_t2p_top_187273_done____0d5a92b846.value = value_329
        value_330 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc(state)
        state.global_t2p_rt_core_ts_t2p_top_187322_done____b36d2deced.value = value_330
        value_331 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee6accc372(state)
        state.global_t2p_rt_core_ts_t2p_top_187369_done____b6fd7b4f97.value = value_331
        value_332 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bd8b1ce564(state)
        state.global_t2p_rt_core_ts_t2p_top_187420_done____d3397c23e0.value = value_332
        value_333 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8a7d7b9871(state)
        state.global_t2p_rt_core_ts_t2p_top_187477_done____e3cb192488.value = value_333
        value_334 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab(state)
        state.global_t2p_rt_core_ts_t2p_top_187524_done____68fbd1c17b.value = value_334
        value_335 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30(state)
        state.global_t2p_rt_core_ts_t2p_top_187577_done____8acd83d1ad.value = value_335
        value_336 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efcc48c5fc(state)
        state.global_t2p_rt_core_ts_t2p_top_187626_done____61172c399c.value = value_336
        value_337 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748(state)
        state.global_t2p_rt_core_ts_t2p_top_187689_done____a1f1153518.value = value_337
        value_338 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3(state)
        state.global_t2p_rt_core_ts_t2p_top_187744_done____6a9021bf2e.value = value_338
        value_339 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2(state)
        state.global_t2p_rt_core_ts_t2p_top_187805_done____e200e0edd8.value = value_339
        value_340 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d38bf305bf(state)
        state.global_t2p_rt_core_ts_t2p_top_187866_done____569140ca8c.value = value_340
        value_341 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_76ce74562f(state)
        state.global_t2p_rt_core_ts_t2p_top_187925_done____b17a183591.value = value_341
        value_342 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099(state)
        state.global_t2p_rt_core_ts_t2p_top_187984_done____a12c34821b.value = value_342
        value_343 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_612fa4872d(state)
        state.global_t2p_rt_core_ts_t2p_top_188055_done____51d09be3a7.value = value_343
        value_344 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_50265cb85d(state)
        state.global_t2p_rt_core_ts_t2p_top_188126_done____b8af28488f.value = value_344
        value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc(state)
        state.global_t2p_rt_core_ts_t2p_top_188179_done____2287f3b23b.value = value_345
        value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6c97ba42d3(state)
        state.global_t2p_rt_core_ts_t2p_top_188231_done____d0692fea15.value = value_346
        value_347 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670(state)
        state.global_t2p_rt_core_ts_t2p_top_188282_done____e207b8de66.value = value_347
        value_348 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953(state)
        state.global_t2p_rt_core_ts_t2p_top_188491_done____dca9de14e1.value = value_348
        value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_136cd2a745(state)
        state.global_t2p_rt_core_ts_t2p_top_188571_done____de8168073c.value = value_349
        value_350 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ec7e32b8f9(state)
        state.global_t2p_rt_core_ts_t2p_top_188649_done____1d017ec5e7.value = value_350
        value_351 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425(state)
        state.global_t2p_rt_core_ts_t2p_top_188666_done____14054c3169.value = value_351
        value_352 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd(state)
        _roots.operands[-1].append(value_352)
        state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.value = value_352
        value_353 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_217fef80ef(state)
        _roots.operands[-1].append(value_353)
        state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c.value = value_353
        value_354 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49037710d3(state)
        _roots.operands[-1].append(value_354)
        state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87.value = value_354
        value_355 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a049bcfa80(state)
        _roots.operands[-1].append(value_355)
        state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac.value = value_355
        value_356 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed(state)
        _roots.operands[-1].append(value_356)
        state.global_t2p_rt_core_ts_weakMapClassCache_202658__af5277fe36.value = value_356
        value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_02924b4204(state)
        _roots.operands[-1].append(value_357)
        state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37.value = value_357
        value_358 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6580069801(state)
        _roots.operands[-1].append(value_358)
        state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.value = value_358
        value_359 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167(state)
        state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.value = value_359
        value_360 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b34817a043(state)
        state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.value = value_360
        value_361 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23(state)
        _roots.operands[-1].append(value_361)
        state.global_t2p_rt_core_ts_realmJobFinalizers_288905_c808a0b6ba.value = value_361
        value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d28412faf2(state)
        _roots.operands[-1].append(value_362)
        state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8.value = value_362
        value_363 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_07d73273df(state)
        _roots.operands[-1].append(value_363)
        state.global_t2p_rt_core_ts_realmExit_289004____92f8255da7.value = value_363
        value_364 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea(state)
        state.global_t2p_rt_core_ts_realmExitInstalled_289041_bfec1c7be9.value = value_364
        value_365 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fa18faef89(state)
        _roots.operands[-1].append(value_365)
        state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545.value = value_365
        value_366 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0(state)
        _roots.operands[-1].append(value_366)
        state.global_t2p_rt_core_ts_realmHostRelease_289148___f57757387d.value = value_366
        value_367 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc(state)
        state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49.value = value_367
        value_368 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c(state)
        state.global_t2p_rt_core_ts_t2p_top_292550_done____1fe0eb27e0.value = value_368
        value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99c7db5e6f(state)
        state.global_t2p_rt_core_ts_t2p_top_292651_done____aa4555d864.value = value_369
        value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd8d90761b(state)
        state.global_t2p_rt_core_ts_t2p_top_292669_done____5f9a8dc800.value = value_370
        value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b8384e5(state)
        state.global_t2p_rt_core_ts_t2p_top_292732_done____1cf76959e6.value = value_371
        value_372 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b6827c822a(state)
        state.global_t2p_rt_core_ts_t2p_top_292799_done____6a26bab511.value = value_372
        value_373 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d(state)
        state.global_t2p_rt_core_ts_t2p_top_292860_done____3ff7fdb833.value = value_373
        value_374 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9(state)
        state.global_t2p_rt_core_ts_t2p_top_292923_done____0c9dfb4c02.value = value_374
        value_375 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa(state)
        state.global_t2p_rt_core_ts_t2p_top_292987_done____263767e230.value = value_375
        value_376 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf1a1d95f8(state)
        state.global_t2p_rt_core_ts_t2p_top_293049_done____3112c997df.value = value_376
        value_377 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5891ddf643(state)
        state.global_t2p_rt_core_ts_t2p_top_293123_done____29232c27b9.value = value_377
        value_378 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c(state)
        state.global_t2p_rt_core_ts_t2p_top_293200_done____4177c8d300.value = value_378
        value_379 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed(state)
        state.global_t2p_rt_core_ts_t2p_top_293261_done____5bde6c8d14.value = value_379
        value_380 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5(state)
        state.global_t2p_rt_core_ts_t2p_top_293300_done____163eb465ea.value = value_380
        value_381 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c(state)
        _roots.operands[-1].append(value_381)
        state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980.value = value_381
        value_382 = unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e(state)
        _roots.operands[-1].append(value_382)
        state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156.value = value_382
        value_383 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441(state)
        _roots.operands[-1].append(value_383)
        state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76.value = value_383
        value_384 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d(state)
        _roots.operands[-1].append(value_384)
        state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.value = value_384
        value_385 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e(state)
        _roots.operands[-1].append(value_385)
        state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002.value = value_385
        value_386 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd(state)
        state.global_t2p_rt_promise_ts_t2p_top_1543_done____0144e26508.value = value_386
        value_387 = unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd(state)
        state.global_t2p_rt_promise_ts_t2p_top_22898_done____b2580145d5.value = value_387
        value_388 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_t2p_u7432705f7274_1d7dee9d1e(state)
        _roots.operands[-1].append(value_388)
        state.global_t2p_rt_host_process_ts_environmentChange_7290217580.value = value_388
        value_389 = unit_fa6768f26563.fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_24ecf281fb(state)
        state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.value = value_389
        value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_804642a502(state)
        state.global_t2p_rt_module_ts_entrySelected_1444____f3010ef3ea.value = value_390
        value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_f201a56a70(state)
        state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a.value = value_391
        value_392 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_t2p_u7432705f72_883361466c(state)
        _roots.operands[-1].append(value_392)
        state.global_t2p_rt_module_exports_ts_sources_1761____be5a6626e8.value = value_392
        value_393 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_t2p_u7432705f72_197bec32d9(state)
        state.global_t2p_rt_module_exports_ts_linking_1793____db7574f22e.value = value_393
        value_394 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_t2p_u7432705f72745_f36771ec6d(state)
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = value_394
        value_395 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_1ba4f22ff2(state)
        _roots.operands[-1].append(value_395)
        state.global_t2p_rt_message_clone_ts_mapPrototype_857_4f8206b4eb.value = value_395
        value_396 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_9370291308(state)
        _roots.operands[-1].append(value_396)
        state.global_t2p_rt_message_clone_ts_setPrototype_862_013a8da103.value = value_396
        value_397 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_5017740b10(state)
        _roots.operands[-1].append(value_397)
        state.global_t2p_rt_message_clone_ts_weakMapConstruct_c786f0db78.value = value_397
        value_398 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_a1a3f3fcaf(state)
        _roots.operands[-1].append(value_398)
        state.global_t2p_rt_message_clone_ts_weakSetConstruct_841c2dbd44.value = value_398
        value_399 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4e55977a59(state)
        _roots.operands[-1].append(value_399)
        state.global_t2p_rt_message_clone_ts_weakMapPrototype_11339d11d0.value = value_399
        value_400 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_3dd28878b1(state)
        _roots.operands[-1].append(value_400)
        state.global_t2p_rt_message_clone_ts_weakSetPrototype_b1eacc9484.value = value_400
        value_401 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_t2p_u7432705f727_4fa50747e6(state)
        _roots.operands[-1].append(value_401)
        state.global_t2p_rt_message_clone_ts_baseToString_889_e279a516bc.value = value_401
        value_402 = unit_be57b8cdc201.fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_9e38163fb6(state)
        _roots.operands[-1].append(value_402)
        state.global_t2p_rt_json_ts_jsonGlobalCache_909____f08b400a3d.value = value_402
        value_403 = unit_be57b8cdc201.fn_t2p_rt_json_ts_t2p_u7432705f72745f6a736f_e484a51bec(state)
        state.global_t2p_rt_json_ts_hexDigits_10515____a0b7ed68c9.value = value_403
        value_404 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912(state)
        _roots.operands[-1].append(value_404)
        state.global_t2p_rt_regexp_ts_regExpGlobalCache_1524__36ac2150b4.value = value_404
        value_405 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9(state)
        _roots.operands[-1].append(value_405)
        state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.value = value_405
        value_406 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7c51adbff7(state)
        _roots.operands[-1].append(value_406)
        state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0.value = value_406
        value_407 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2e1b2c2b62(state)
        state.global_t2p_rt_regexp_ts_t2p_top_1805_done____1202031422.value = value_407
        value_408 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea(state)
        _roots.operands[-1].append(value_408)
        state.global_t2p_rt_regexp_ts_compiledSources_1873____6759b50e4f.value = value_408
        value_409 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2(state)
        _roots.operands[-1].append(value_409)
        state.global_t2p_rt_regexp_ts_compiledPrograms_1910___4748943afe.value = value_409
        value_410 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d04a904954(state)
        _roots.operands[-1].append(value_410)
        state.global_t2p_rt_regexp_ts_compiledFlags_1955____201c54b8e9.value = value_410
        value_411 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_480d428aeb(state)
        _roots.operands[-1].append(value_411)
        state.global_t2p_rt_regexp_ts_caseAliases_1990____e0d30fa291.value = value_411
        value_412 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450(state)
        _roots.operands[-1].append(value_412)
        state.global_t2p_rt_regexp_ts_builtinExec_39724____41b817384d.value = value_412
        value_413 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5(state)
        state.global_t2p_rt_regexp_ts_t2p_top_55561_done____9d2f498b45.value = value_413
        value_414 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_456c92177b(state)
        state.global_t2p_rt_regexp_ts_t2p_top_55624_done____f499ee4f77.value = value_414
        value_415 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5b0467c497(state)
        state.global_t2p_rt_regexp_ts_t2p_top_55692_done____9f6a1f455a.value = value_415
        value_416 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_70f8ed0659(state)
        state.global_t2p_rt_regexp_ts_t2p_top_55791_done____f09f829ef8.value = value_416
        value_417 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4586832665(state)
        state.global_t2p_rt_regexp_ts_t2p_top_55902_done____f4bf9a8437.value = value_417
        value_418 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c4280ebc68(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56023_done____c99c3c28f6.value = value_418
        value_419 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7750911ed4(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56141_done____13ed788f62.value = value_419
        value_420 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_96878e200e(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56268_done____19b36484ed.value = value_420
        value_421 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_e74763acd3(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56403_done____f313462b8c.value = value_421
        value_422 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56536_done____76a860e37f.value = value_422
        value_423 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ddacf743a8(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56663_done____830dc2c730.value = value_423
        value_424 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56792_done____a18701bf7c.value = value_424
        value_425 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_75320ea185(state)
        state.global_t2p_rt_regexp_ts_t2p_top_56920_done____9a02ff002a.value = value_425
        value_426 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_a08b9e4ebc(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57055_done____6cf2639b4d.value = value_426
        value_427 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_8ae15dd918(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57193_done____2f1bbca1b2.value = value_427
        value_428 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_de6bc4f835(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57308_done____877dcd7ed4.value = value_428
        value_429 = unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57443_done____2a2259f50c.value = value_429
        value_430 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_68f1c4d3f2(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57582_done____1ce88a15d8.value = value_430
        value_431 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_90e0a19485(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57730_done____b5ceb946b6.value = value_431
        value_432 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2c0956b277(state)
        state.global_t2p_rt_regexp_ts_t2p_top_57875_done____52ba033b7c.value = value_432
        value_433 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c6d6f915ca(state)
        state.global_t2p_rt_regexp_ts_t2p_top_58017_done____89a52f6120.value = value_433
        value_434 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6(state)
        state.global_t2p_rt_regexp_ts_t2p_top_58156_done____e014abadf0.value = value_434
        value_435 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d911c7336c(state)
        state.global_t2p_rt_regexp_ts_t2p_top_58219_done____8069f71bd4.value = value_435
        value_436 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_t2p_u7432705f72745f6_ed68bba777(state)
        _roots.operands[-1].append(value_436)
        state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be.value = value_436
        value_437 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_e20e6c4726(state)
        _roots.operands[-1].append(value_437)
        state.global_t2p_rt_date_ts_constructorCache_911____bf144042a8.value = value_437
        value_438 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_c8d723d903(state)
        _roots.operands[-1].append(value_438)
        state.global_t2p_rt_date_ts_weekdays_3661____acb073217a.value = value_438
        value_439 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_t2p_u7432705f72745f646174_643d5e3d05(state)
        _roots.operands[-1].append(value_439)
        state.global_t2p_rt_date_ts_months_3732____dd77a7c903.value = value_439
        value_440 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_e894cab408(state)
        _roots.operands[-1].append(value_440)
        state.global_t2p_rt_generator_ts_states_1129____fa886ab8b7.value = value_440
        value_441 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_199f1e810e(state)
        _roots.operands[-1].append(value_441)
        state.global_t2p_rt_generator_ts_missingState_1201____0e3ae61f5c.value = value_441
        value_442 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_83a182dd01(state)
        _roots.operands[-1].append(value_442)
        state.global_t2p_rt_generator_ts_prototypeCache_1320__8e27d45f03.value = value_442
        value_443 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_4324ffcf09(state)
        _roots.operands[-1].append(value_443)
        state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e.value = value_443
        value_444 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_eb925778d8(state)
        _roots.operands[-1].append(value_444)
        state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484.value = value_444
        value_445 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_5b11bcd113(state)
        _roots.operands[-1].append(value_445)
        state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.value = value_445
        value_446 = unit_52c46920150d.fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_fba21b0bb3(state)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.value = value_446

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_js.runtime" in state._packages: return
        if "pcc_js.runtime" in state._package_errors: raise state._package_errors["pcc_js.runtime"]
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_js.runtime"] = error
            raise
        state._packages.add("pcc_js.runtime")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "floorNumber":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_be0549a9825c.fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "numberRadixText":
                if len(args) != 2: raise TypeError('direct function argument count')
                try:
                    value = unit_be0549a9825c.fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829(state, _Cell(args[0]), _Cell(args[1]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "truncNumber":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_be0549a9825c.fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "utf16Length":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_be0549a9825c.fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
